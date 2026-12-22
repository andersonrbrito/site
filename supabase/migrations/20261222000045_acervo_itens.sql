-- Anderson OS · migration 0045 · AcervO_: itens que o Anderson adiciona pelo painel.
-- O resto do acervo vem de painel/acervo/publico.json e do privado.json no Mac (tools/acervo_sync.py).
-- A imagem é uma miniatura pequena em data URI (limitada), para não usar o Storage. Sem DELETE: arquivar com archived_at.

create table if not exists public.acervo_itens (
  id          uuid primary key default gen_random_uuid(),
  nome        text not null check (length(nome) between 1 and 120),
  descricao   text not null check (length(descricao) between 1 and 1000),
  categoria   text not null check (categoria ~ '^[a-z0-9-]{2,40}$'),
  grupo       text check (length(grupo) <= 60),
  quando      text check (length(quando) <= 500),
  pedido      text check (length(pedido) <= 2000),
  caminho     text check (length(caminho) <= 500),
  link        text check (length(link) <= 500 and link ~* '^https?://'),
  video       text check (length(video) <= 500 and video ~* '^https?://'),
  imagem      text check (length(imagem) <= 160000 and imagem ~ '^data:image/(webp|jpeg|png);base64,'),
  version     int not null default 1,
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  archived_at timestamptz,
  source      text not null default 'painel',
  created_by_user uuid,
  created_by_integration uuid
);

create trigger trg_stamp before insert on public.acervo_itens for each row execute function app_private.stamp_origin();
create trigger trg_before_update before update on public.acervo_itens for each row execute function app_private.before_update();
create trigger trg_log after insert or update on public.acervo_itens for each row execute function app_private.log_change();
alter table public.acervo_itens enable row level security;
create policy acervo_itens_sel on public.acervo_itens for select to authenticated using (app_private.can('prompts'));
create policy acervo_itens_ins on public.acervo_itens for insert to authenticated with check (app_private.can('prompts'));
create policy acervo_itens_upd on public.acervo_itens for update to authenticated using (app_private.can('prompts')) with check (app_private.can('prompts'));
grant select, insert, update on public.acervo_itens to authenticated;
grant all on public.acervo_itens to service_role;
