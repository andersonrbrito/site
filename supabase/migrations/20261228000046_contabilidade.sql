-- Anderson OS · migration 0046 · ContabilidadE_: contas da empresa, pró-labore, impostos e fechamento do mês.
-- Entradas continuam em public.receitas (0030) e assinaturas em public.subscriptions (0022): nada é duplicado.
-- O repositório é PÚBLICO: CNPJ, salário e metas NÃO entram aqui. Eles são gravados pela tela (Configuração)
-- ou por um SQL guardado fora do Git (anderson_Os/00_admin).
-- Sem DELETE: arquivar com archived_at.

create table public.empresa_config (
  id            uuid primary key default gen_random_uuid(),
  slug          text not null unique default 'empresa' check (slug ~ '^[a-z0-9-]{2,40}$'),
  nome          text not null check (length(nome) between 1 and 120),
  cnpj          text check (cnpj ~ '^[0-9]{14}$'),
  regime        text not null default 'simples' check (regime in ('simples','mei','presumido')),
  anexo         text not null default 'III' check (anexo in ('III','V')),
  aliquota_iii  numeric(5,2) not null default 6 check (aliquota_iii between 0 and 100),
  aliquota_v    numeric(5,2) not null default 15.5 check (aliquota_v between 0 and 100),
  inss_pct      numeric(5,2) not null default 11 check (inss_pct between 0 and 100),
  inss_teto     numeric(12,2) not null default 8475.55 check (inss_teto >= 0),
  salario_bruto numeric(12,2) not null default 0 check (salario_bruto >= 0),
  salario_dia   int not null default 10 check (salario_dia between 1 and 28),
  salario_inicio date,                                    -- primeiro mês com pró-labore
  meta_mensal   numeric(12,2) not null default 0 check (meta_mensal >= 0),
  contador_mensal numeric(12,2) not null default 0 check (contador_mensal >= 0),
  fatura_dia    int not null default 10 check (fatura_dia between 1 and 28),
  caixa_inicial numeric(14,2) not null default 0,         -- saldo da conta PJ no início do dia caixa_desde
  caixa_desde   date not null default (now() at time zone 'America/Sao_Paulo')::date,
  version       int not null default 1,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now(),
  archived_at   timestamptz,
  source        text not null default 'painel',
  created_by_user uuid,
  created_by_integration uuid
);
select app_private.std_table('empresa_config', 'financeiro');

create table public.lancamentos (
  id            uuid primary key default gen_random_uuid(),
  chave         text unique check (length(chave) <= 80),  -- ex.: das-2027-02 (impede lançar a mesma conta duas vezes)
  dia           date not null,                            -- vencimento
  categoria     text not null check (categoria in ('pro_labore','inss_irrf','das','contador','assinaturas','ferramenta','equipamento','freelancer','anuncio','lucro','outro')),
  descricao     text not null check (length(descricao) between 1 and 300),
  valor         numeric(12,2) not null check (valor >= 0),        -- o que sai do caixa
  valor_bruto   numeric(12,2) check (valor_bruto >= valor),       -- só pró-labore
  status        text not null default 'previsto' check (status in ('previsto','pago')),
  pago_em       date,
  aprovado_em   timestamptz,                              -- saque do pró-labore: só o Anderson aprova, na tela
  nota          text check (length(nota) <= 500),
  banco_id      text unique check (length(banco_id) <= 120), -- identificador da movimentação no extrato (impede importar duas vezes)
  version       int not null default 1,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now(),
  archived_at   timestamptz,
  source        text not null default 'painel',
  created_by_user uuid,
  created_by_integration uuid,
  check ((status = 'pago') = (pago_em is not null)),
  constraint saque_aprovado check (categoria <> 'pro_labore' or status = 'previsto' or aprovado_em is not null)
);
create index lancamentos_dia on public.lancamentos (dia);
select app_private.std_table('lancamentos', 'financeiro');

alter table public.receitas add column banco_id text unique check (length(banco_id) <= 120);

create table public.fechamentos (
  id            uuid primary key default gen_random_uuid(),
  mes           text not null unique check (mes ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'),
  resumo        text not null check (length(resumo) between 1 and 8000),
  dados         jsonb not null default '{}'::jsonb,
  version       int not null default 1,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now(),
  archived_at   timestamptz,
  source        text not null default 'painel',
  created_by_user uuid,
  created_by_integration uuid
);
select app_private.std_table('fechamentos', 'financeiro');
create trigger trg_event after insert on public.fechamentos for each row execute function app_private.emit_event('contabilidade', 'mes');

-- Página de ganhos por vídeo encerrada em 2026-12-28: tira a skill e a rotina das listas.
update public.skills_catalogo set archived_at = now(), instalada = false where slug = 'ganhos-duracoes' and archived_at is null;
update public.agent_jobs set archived_at = now(), enabled = false where task_id = 'ganhos-duracoes-diario' and archived_at is null;

-- agent_write: tudo da 0044 + receitas (só insert), lancamentos (insert previsto e baixa) e fechamentos (upsert por mês).
-- empresa_config fica de fora: só o Anderson muda salário, meta e alíquota.
create or replace function public.agent_write(p_integration uuid, p_op text, p_table text, p_rows jsonb, p_id uuid default null, p_version int default null)
returns jsonb language plpgsql security definer set search_path = public as $$
declare
  ins_ok  text[] := array['posts','reports','social_stats','reel_stats','x_goal_entries','radar_items','miner_links','miner_profiles','agenda_cache','jobs','carrosseis',
                          'agent_jobs','agent_runs','pautas','mapas','sticky_notes','perfis','emails','produtos','social_inbox','aprovacoes','prospects','skills_catalogo','receitas','lancamentos','fechamentos'];
  conf    jsonb  := '{"social_stats":"day,platform","reel_stats":"day,shortcode","x_goal_entries":"day","miner_profiles":"url","agenda_cache":"id","agent_jobs":"task_id","agent_runs":"session_id","perfis":"slug","emails":"gmail_id","produtos":"slug","aprovacoes":"arquivo","skills_catalogo":"slug","fechamentos":"mes"}';
  upd_ok  text[] := array['post_requests','claude_requests'];
  cols text; setc text; n int; r jsonb;
begin
  perform app_private.agent_begin(p_integration);
  if p_op in ('insert','upsert') then
    if not (p_table = any(ins_ok)) then raise exception 'tabela não permitida: %', p_table; end if;
    if jsonb_typeof(p_rows) <> 'array' or jsonb_array_length(p_rows) = 0 then raise exception 'rows vazio'; end if;
    if p_table = 'posts' then
      p_rows := (select jsonb_agg((x - 'status' - 'scheduled_at' - 'posted_at' - 'external_url') || '{"status":"pending"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'carrosseis' then
      p_rows := (select jsonb_agg((x - 'status') || '{"status":"rascunho"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'social_inbox' then
      if p_op <> 'insert' then raise exception 'social_inbox só aceita insert'; end if;
      p_rows := (select jsonb_agg((x - 'id' - 'status' - 'reply_text' - 'auto_rule' - 'archived_at' - 'version') || '{"status":"novo"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'prospects' then
      if p_op <> 'insert' then raise exception 'prospects só aceita insert'; end if;
      p_rows := (select jsonb_agg((x - 'id' - 'status' - 'version' - 'archived_at') || '{"status":"novo"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'aprovacoes' then
      p_rows := (select jsonb_agg((x - 'id' - 'status' - 'comentario' - 'decidido_em' - 'publicado_em' - 'url_publicado' - 'version' - 'archived_at') || '{"status":"pendente"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'skills_catalogo' then  -- a escolha é do Anderson: o agente nunca manda escolha
      p_rows := (select jsonb_agg(x - 'id' - 'escolha' - 'version' - 'archived_at') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'receitas' then  -- só registra entrada nova; corrigir ou arquivar é no painel
      if p_op <> 'insert' then raise exception 'receitas só aceita insert'; end if;
      p_rows := (select jsonb_agg(x - 'id' - 'version' - 'archived_at') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'lancamentos' then  -- conta nova do agente entra sempre como prevista
      if p_op <> 'insert' then raise exception 'lancamentos só aceita insert'; end if;
      p_rows := (select jsonb_agg((x - 'id' - 'status' - 'pago_em' - 'aprovado_em' - 'version' - 'archived_at') || '{"status":"previsto"}') from jsonb_array_elements(p_rows) x);
    end if;
    if p_table = 'fechamentos' then
      p_rows := (select jsonb_agg(x - 'id' - 'version' - 'archived_at') from jsonb_array_elements(p_rows) x);
    end if;
    select string_agg(quote_ident(k), ',') into cols from jsonb_object_keys(p_rows->0) k;
    if p_op = 'insert' then
      execute format('insert into public.%I (%s) select %s from jsonb_populate_recordset(null::public.%I, $1)%s', p_table, cols, cols, p_table,
        case when p_table in ('miner_links','miner_profiles','jobs') then ' on conflict (url) do nothing'
             when p_table in ('carrosseis','mapas','produtos','skills_catalogo') then ' on conflict (slug) do nothing'
             when p_table in ('lancamentos','receitas') then ' on conflict do nothing'
             when p_table = 'pautas' then ' on conflict (chave) do nothing'
             when p_table = 'emails' then ' on conflict (gmail_id) do nothing'
             when p_table = 'aprovacoes' then ' on conflict (arquivo) do nothing'
             when p_table = 'prospects' then ' on conflict (pesquisa, nome, cidade) do nothing'
             when p_table = 'social_inbox' then ' on conflict (platform, kind, external_id) do nothing' else '' end) using p_rows;
    else
      if conf->>p_table is null then raise exception 'upsert não permitido em %', p_table; end if;
      select string_agg(format('%I = excluded.%I', k, k), ',') into setc from jsonb_object_keys(p_rows->0) k where k <> all(string_to_array(conf->>p_table, ','));
      execute format('insert into public.%I (%s) select %s from jsonb_populate_recordset(null::public.%I, $1) on conflict (%s) do update set %s',
        p_table, cols, cols, p_table, conf->>p_table, setc) using p_rows;
    end if;
    get diagnostics n = row_count;
    return jsonb_build_object('ok', true, 'rows', n);
  elsif p_op = 'update' then
    if p_table = 'aprovacoes' then
      r := p_rows->0;
      if coalesce((r->>'arquivar')::boolean, false) then
        update public.aprovacoes set archived_at = now() where id = p_id and version = p_version and status = 'pendente';
      else
        update public.aprovacoes set sugestao_em = coalesce((r->>'sugestao_em')::timestamptz, sugestao_em), sugestao_nota = coalesce(r->>'sugestao_nota', sugestao_nota)
         where id = p_id and version = p_version;
      end if;
      get diagnostics n = row_count;
      if n = 0 then raise exception 'conflito de versão, não encontrado ou já decidido'; end if;
      return jsonb_build_object('ok', true);
    end if;
    if p_table = 'carrosseis' then
      r := p_rows->0;
      update public.carrosseis set slides = coalesce(r->'slides', slides), legenda = coalesce(r->>'legenda', legenda),
             fontes = coalesce(r->'fontes', fontes), notas = coalesce(r->>'notas', notas), titulo = coalesce(r->>'titulo', titulo)
       where id = p_id and version = p_version and archived_at is null;
      get diagnostics n = row_count;
      if n = 0 then raise exception 'conflito de versão ou não encontrado'; end if;
      return jsonb_build_object('ok', true);
    end if;
    if p_table = 'lancamentos' then  -- baixa de conta: só valor, status, data e vínculo com o extrato (quando o Anderson avisa que pagou)
      r := p_rows->0;
      update public.lancamentos set valor = coalesce((r->>'valor')::numeric, valor), status = coalesce(r->>'status', status),
             pago_em = case when r ? 'pago_em' then (r->>'pago_em')::date else pago_em end, banco_id = coalesce(banco_id, r->>'banco_id')
       where id = p_id and version = p_version and archived_at is null;
      get diagnostics n = row_count;
      if n = 0 then raise exception 'conflito de versão ou não encontrado'; end if;
      return jsonb_build_object('ok', true);
    end if;
    if not (p_table = any(upd_ok)) then raise exception 'update não permitido em %', p_table; end if;
    r := p_rows->0;
    execute format('update public.%I set status = coalesce($1->>''status'', status), result_note = coalesce($1->>''result_note'', result_note), done_at = coalesce(($1->>''done_at'')::timestamptz, done_at) where id = $2 and version = $3', p_table)
      using r, p_id, p_version;
    get diagnostics n = row_count;
    if n = 0 then raise exception 'conflito de versão ou não encontrado'; end if;
    return jsonb_build_object('ok', true);
  end if;
  raise exception 'operação desconhecida';
end $$;
revoke all on function public.agent_write(uuid, text, text, jsonb, uuid, int) from public, anon, authenticated;
grant execute on function public.agent_write(uuid, text, text, jsonb, uuid, int) to service_role;
