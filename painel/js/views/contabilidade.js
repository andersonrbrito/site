import { h, fmtDate, todayISO } from "../util.js";
import { pageHead, panel, alertBox, toast, form, field, input, select } from "../ui.js";
import * as C from "../contabil.js?v=20261228c";
import { brl, V, ic, diaCurto, avatar, tabela, dinheiro, barra, gaveta, lancar, extrato, importar, saque } from "./contabil-banco.js?v=20261228c";
import { assinaturas } from "./contabil-assinaturas.js?v=20261228c";

// ContabilidadE_: a conta PJ no painel. Entradas (receitas), saídas e contas (lancamentos), pró-labore e impostos.
// Os cálculos ficam em contabil.js, o mesmo arquivo que o agente usa.
const pct = (v) => `${(v * 100).toLocaleString("pt-BR", { maximumFractionDigits: 1 })}%`;
const nomeMes = (m) => new Date(m + "-15T12:00:00Z").toLocaleDateString("pt-BR", { month: "long", year: "numeric", timeZone: "UTC" });
const num = C.num;
const ui = { tela: "extrato", aba: "tudo", busca: "" }; // continua igual quando a tela recarrega os dados
const OCULTO = "ct-oculto";

export default async function contabilidade({ sb, query, refresh }) {
  const hoje = todayISO(), atual = C.mesDe(hoje);
  const q = query?.get?.("mes") ?? query?.mes, mes = /^\d{4}-(0[1-9]|1[0-2])$/.test(q || "") ? q : atual;
  const { data: cfg, error: e0 } = await sb.from("empresa_config").select("*").eq("slug", "empresa").is("archived_at", null).maybeSingle();
  if (e0) return h("div", { class: "page" }, pageHead("Contabilidade", "empresa e pró-labore"), alertBox("Não foi possível carregar. Se é a primeira vez, falta rodar a migration 0046 no Supabase."));

  const salvarConfig = async (fd) => {
    const g = (k) => fd.get(k), n = Object.fromEntries(["salario_bruto", "meta_mensal", "contador_mensal", "caixa_inicial", "aliquota_iii", "aliquota_v", "inss_pct", "inss_teto"].map((k) => [k, num(g(k))]));
    if (Object.values(n).some(Number.isNaN)) return { ok: false, error: "Confira os valores: use só números, como 1.234,56." };
    const cnpj = String(g("cnpj") || "").replace(/\D/g, "");
    if (cnpj && cnpj.length !== 14) return { ok: false, error: "O CNPJ precisa ter 14 números." };
    if (!g("caixa_desde")) return { ok: false, error: "Informe a data do saldo inicial." };
    const row = { ...n, nome: g("nome").trim() || "Empresa", cnpj: cnpj || null, anexo: g("anexo"), salario_dia: +g("salario_dia"), fatura_dia: +g("fatura_dia"), salario_inicio: g("salario_inicio") ? g("salario_inicio") + "-01" : null, caixa_desde: g("caixa_desde") };
    const r = cfg ? await sb.from("empresa_config").update(row).eq("id", cfg.id).eq("version", cfg.version).select("id").maybeSingle()
      : await sb.from("empresa_config").insert({ slug: "empresa", ...row }).select("id").maybeSingle();
    if (r.error || !r.data) return { ok: false, error: r.error ? "Não foi possível salvar. Confira os dias (1 a 28) e os valores." : "Os dados mudaram em outra aba. Recarregue a página." };
    refresh(); return { ok: true };
  };
  const c = cfg || { nome: "", anexo: "III", aliquota_iii: 6, aliquota_v: 15.5, inss_pct: 11, inss_teto: 8475.55, salario_dia: 10, fatura_dia: 10, caixa_desde: hoje, caixa_inicial: 0, salario_bruto: 0, meta_mensal: 0, contador_mensal: 0 };
  const configForm = (fechar) => form(async (fd) => { const r = await salvarConfig(fd); if (r.ok) fechar?.(); return r; }, { reset: false },
    h("div", { class: "grid2" }, field("Nome da empresa", input("nome", { value: c.nome, maxlength: 120, required: true })), field("CNPJ", input("cnpj", { value: c.cnpj || "", inputmode: "numeric", maxlength: 18 }))),
    h("div", { class: "grid2" }, field("Pró-labore bruto", dinheiro("salario_bruto", c.salario_bruto)), field("Meta de faturamento por mês", dinheiro("meta_mensal", c.meta_mensal))),
    h("div", { class: "grid2" }, field("Dia do pagamento", input("salario_dia", { type: "number", min: 1, max: 28, value: c.salario_dia })), field("Primeiro mês com pró-labore", input("salario_inicio", { type: "month", value: c.salario_inicio ? C.mesDe(c.salario_inicio) : "" }))),
    h("div", { class: "grid2" }, field("Saldo inicial da conta PJ", dinheiro("caixa_inicial", c.caixa_inicial)), field("Data desse saldo", input("caixa_desde", { type: "date", value: c.caixa_desde }))),
    h("div", { class: "grid2" }, field("Contador por mês", dinheiro("contador_mensal", c.contador_mensal)), field("Dia da fatura do cartão", input("fatura_dia", { type: "number", min: 1, max: 28, value: c.fatura_dia }))),
    h("div", { class: "grid2" }, field("Anexo do Simples", select("anexo", [["III", "Anexo III"], ["V", "Anexo V"]], c.anexo)), field("Teto do INSS", dinheiro("inss_teto", c.inss_teto))),
    h("div", { class: "grid2" }, field("Alíquota Anexo III (%)", dinheiro("aliquota_iii", c.aliquota_iii)), field("Alíquota Anexo V (%)", dinheiro("aliquota_v", c.aliquota_v))),
    field("INSS do pró-labore (%)", dinheiro("inss_pct", c.inss_pct)),
    h("button", { class: "btn", type: "submit" }, "Salvar configuração"));
  if (!cfg) return h("div", { class: "page" }, pageHead("Contabilidade", "empresa e pró-labore"), panel("Configuração", {}, h("p", { class: "note" }, "Preencha os dados da empresa para começar."), configForm()));

  const de = [cfg.caixa_desde, C.somaMes(mes < atual ? mes : atual, -13) + "-01"].sort()[0];
  const [rec, lan, sub, fec, fx] = await Promise.all([
    sb.from("receitas").select("id, dia, valor, tipo, descricao, version, banco_id").is("archived_at", null).gte("dia", de).order("dia", { ascending: false }),
    sb.from("lancamentos").select("*").gte("dia", de).order("dia"), // com arquivados: conta removida não volta como sugestão
    sb.from("subscriptions").select("*").is("archived_at", null),
    sb.from("fechamentos").select("mes, resumo").is("archived_at", null).order("mes", { ascending: false }).limit(1),
    C.rates(),
  ]);
  if ([rec, lan, sub, fec].some((r) => r.error)) return h("div", { class: "page" }, pageHead("Contabilidade", "empresa e pró-labore"), alertBox("Não foi possível carregar as contas. Recarregue a página."));
  const receitas = rec.data, todos = lan.data, lancamentos = todos.filter((l) => !l.archived_at), subs = sub.data;

  const previstas = C.contasDoMes(mes, { cfg, subs, receitas, lancamentos, fx: fx.r, mesAtual: atual });
  const porChave = new Map(todos.filter((l) => l.chave).map((l) => [l.chave, l]));
  const faltam = previstas.filter((p) => !porChave.has(p.chave));
  const res = C.resumoMes(mes, { cfg, lancamentos, receitas }), pl = C.proLabore(cfg.salario_bruto, cfg);
  const saldo = C.caixa(cfg, lancamentos, receitas, hoje), ass = C.assinaturasDoMes(subs, mes, fx.r), fr = C.fatorR(mes, lancamentos, receitas);

  const grava = async (l, patch, ok) => {
    const { data, error } = await sb.from("lancamentos").update(patch).eq("id", l.id).eq("version", l.version).select("id").maybeSingle();
    if (error || !data) { toast(error ? "Não foi possível salvar." : "Mudou em outra aba. Recarregue a página.", { kind: "err" }); return false; }
    toast(ok); refresh(); return true;
  };
  const lancarPrevistas = async (e, lista) => {
    e.currentTarget.disabled = true; let n = 0, falhas = 0;
    for (const p of lista) { const { error } = await sb.from("lancamentos").insert({ ...p, status: "previsto" }); if (!error) n++; else if (error.code !== "23505") falhas++; }
    toast(falhas ? `${n} lançadas e ${falhas} com erro. Tente de novo.` : n === 1 ? "Conta lançada." : `${n} contas lançadas.`, falhas ? { kind: "err" } : {}); refresh();
  };

  const pagar = (l, mudou, calc) => gaveta("Pagar conta", (fechar) => h("div", null, h("div", { class: "ct-medio" }, V(l.valor)), h("p", null, l.descricao), h("p", { class: "ct-rot" }, `${l.dia < hoje ? "Venceu" : "Vence"} ${fmtDate(l.dia, false)}`, l.nota ? ` ${l.nota}` : ""),
    mudou ? h("button", { class: "ct-link", type: "button", onclick: () => { fechar(); grava(l, { valor: calc.valor, valor_bruto: calc.valor_bruto ?? null, dia: calc.dia, nota: calc.nota ?? null }, "Valor atualizado."); } }, `O cálculo de hoje dá ${brl(calc.valor)}. Atualizar`) : null,
    form(async (fd) => {
      const valor = num(fd.get("valor")); if (!(valor > 0) || !fd.get("pago_em")) return { ok: false, error: "Confira o valor e a data." };
      const ok = await grava(l, { status: "pago", pago_em: fd.get("pago_em"), valor }, "Conta paga."); if (ok) fechar(); return { ok, message: "", error: "Não foi possível salvar. Recarregue a página." };
    }, { reset: false }, h("div", { class: "grid2" }, field("Valor pago", dinheiro("valor", l.valor)), field("Pago em", input("pago_em", { type: "date", value: hoje }))),
      h("div", { class: "ct-acoes" }, h("button", { class: "btn", type: "submit" }, "Marcar como paga"), h("button", { class: "btn btn-ghost ct-perigo", type: "button", onclick: () => { if (confirm(`Remover "${l.descricao}"?`)) { fechar(); grava(l, { archived_at: new Date().toISOString() }, "Conta removida."); } } }, "Remover")))));
  const linhaConta = (l, prevista) => {
    const tarde = l.dia < hoje, salario = l.categoria === "pro_labore", calc = !prevista && !l.aprovado_em && l.chave && previstas.find((p) => p.chave === l.chave);
    const mudou = calc && Math.abs(calc.valor - Number(l.valor)) >= 0.01 && (fx.ok || l.categoria !== "assinaturas");
    const age = (e) => (salario ? abreTela("pro") : prevista ? lancarPrevistas(e, [l]) : pagar(l, mudou, calc));
    const st = prevista ? "Prevista" : tarde ? "Vencida" : "Em aberto";
    return h("tr", { class: prevista ? "prev" : "" }, h("td", { class: "c-dia" }, diaCurto(l.dia)),
      h("td", { class: "c-desc" }, h("div", null, avatar(l.descricao), h("span", null, h("b", null, l.descricao), h("small", null, `${diaCurto(l.dia)} · ${st}`)))),
      h("td", { class: "c-cat" }, C.CATS[l.categoria]), h("td", { class: "c-st" }, h("span", { class: `ct-st ${tarde && !prevista ? "neg" : ""}` }, st)), h("td", { class: "c-num" }, V(l.valor)),
      h("td", { class: "c-acao" }, h("button", { class: "ct-bt", type: "button", "aria-label": `${salario ? "Ver saque" : prevista ? "Lançar" : "Pagar"}: ${l.descricao}`, onclick: age }, salario ? "Ver saque" : prevista ? "Lançar" : "Pagar")));
  };

  const salvar = async ({ entrada, valor, descricao, dia, categoria, pago }) => {
    const { error } = entrada ? await sb.from("receitas").insert({ descricao, valor, dia, tipo: categoria })
      : await sb.from("lancamentos").insert({ descricao, valor, dia, categoria, status: pago ? "pago" : "previsto", pago_em: pago ? dia : null });
    if (error) return { ok: false, error: "Não foi possível salvar. Tente de novo." };
    toast(entrada ? "Entrada lançada." : pago ? "Saída lançada." : "Conta a pagar lançada."); refresh(); return { ok: true };
  };
  const muda = async (tabela, l, patch, ok) => {
    const { data, error } = await sb.from(tabela).update(patch).eq("id", l.id).eq("version", l.version).select("id").maybeSingle();
    if (error || !data) return { ok: false, error: error ? "Não foi possível salvar." : "Mudou em outra aba. Recarregue a página." };
    if (ok) { toast(ok); refresh(); } return { ok: true };
  };
  const gravarMov = (x, { valor, descricao, dia, categoria }) => (x.ent ? muda("receitas", x.r, { valor, descricao, dia, tipo: categoria }, "Lançamento salvo.") : muda("lancamentos", x.r, { valor, descricao, pago_em: dia, categoria }, "Lançamento salvo."));
  const removerMov = async (x) => { if (!confirm(`Remover "${x.r.descricao}"?`)) return; const r = await muda(x.ent ? "receitas" : "lancamentos", x.r, { archived_at: new Date().toISOString() }, "Lançamento removido."); if (!r.ok) toast(r.error, { kind: "err" }); };

  const aplicar = async (itens, passo) => {
    let ok = 0, falhas = 0, n = 0;
    const um = async (i) => {
      let r;
      if (i.acao === "liga") r = await muda(i.entrada ? "receitas" : "lancamentos", i.alvo, i.alvo.status === "previsto" ? { banco_id: i.id, status: "pago", pago_em: i.dia, valor: i.valor } : { banco_id: i.id });
      else { const b = { banco_id: i.id, dia: i.dia, valor: i.valor, descricao: i.descricao }; const { error } = i.entrada ? await sb.from("receitas").insert({ ...b, tipo: i.categoria }) : await sb.from("lancamentos").insert({ ...b, categoria: i.categoria, status: "pago", pago_em: i.dia }); r = { ok: !error || error.code === "23505" }; }
      if (r.ok) ok++; else falhas++; passo(++n);
    };
    for (let k = 0; k < itens.length; k += 6) await Promise.all(itens.slice(k, k + 6).map((i) => um(i).catch(() => { falhas++; })));
    return { ok, falhas, fim: refresh };
  };
  const arquivo = h("input", { type: "file", accept: ".ofx,.csv,text/csv", hidden: true, onchange: (e) => { const f = e.target.files[0]; e.target.value = ""; if (f) importar(f, { receitas, lancamentos, aplicar }); } });

  const cen = ["III", "V"].map((a) => C.mesPadrao(cfg, ass.total, a));
  const linhaT = (rot, f, cls) => h("tr", { class: cls }, h("th", { scope: "row" }, rot), ...cen.map((x) => h("td", null, f(x))));
  const abertas = lancamentos.filter((l) => l.status === "previsto" && (C.mesDe(l.dia) === mes || (mes === atual && l.dia < hoje)));
  const chaveSaque = `pro-labore-${mes}`, linhaSaque = todos.find((l) => l.chave === chaveSaque), pro = linhaSaque && !linhaSaque.archived_at ? linhaSaque : null;
  const emAberto = [...abertas, ...faltam], outras = emAberto.filter((l) => l.chave !== chaveSaque).reduce((n, l) => n + Number(l.valor), 0), totalAberto = emAberto.reduce((n, l) => n + Number(l.valor), 0);
  const aprovar = async ({ bruto, dia }) => {
    const p = C.proLabore(bruto, cfg), row = { valor: p.liquido, valor_bruto: p.bruto, dia, status: "previsto", pago_em: null, aprovado_em: new Date().toISOString(), archived_at: null };
    const { data, error } = linhaSaque ? await sb.from("lancamentos").update(row).eq("id", linhaSaque.id).eq("version", linhaSaque.version).select("id").maybeSingle()
      : await sb.from("lancamentos").insert({ ...row, chave: chaveSaque, categoria: "pro_labore", descricao: "Pró-labore (líquido)" }).select("id").maybeSingle();
    if (error || !data) return { ok: false, error: error && error.code !== "23505" ? "Não foi possível aprovar. Tente de novo." : "Mudou em outra aba. Recarregue a página." };
    toast("Saque aprovado."); refresh(); return { ok: true };
  };

  const diario = C.saldoDiario(cfg, lancamentos, receitas, mes, hoje), gastos = C.gastosPorCategoria(lancamentos, mes).map((g) => [C.CATS[g.categoria], g.total]);
  const ganhos = Object.entries(C.TIPOS).map(([k, t]) => [t, C.receitaDoMes(receitas.filter((r) => r.tipo === k), mes)]).filter((g) => g[1] > 0).sort((a, b) => b[1] - a[1]);
  const liberado = C.temSalario(cfg, mes), fases = C.fases(mes, cfg, ass.total), meta = Number(cfg.meta_mensal), falta = meta - res.entrou;
  const novo = (tipo) => lancar({ tipo, diaPadrao: mes === atual ? hoje : `${mes}-01`, salvar });
  let oculto = false; try { oculto = localStorage.getItem(OCULTO) === "1"; } catch { /* sem armazenamento local */ }
  const olho = h("button", { class: "ct-olho", type: "button", "aria-pressed": String(oculto), "aria-label": "Ocultar valores", title: "Ocultar valores", onclick: () => { oculto = !oculto; pagina.classList.toggle(OCULTO, oculto); olho.setAttribute("aria-pressed", String(oculto)); try { localStorage.setItem(OCULTO, oculto ? "1" : "0"); } catch { /* idem */ } } }, ic("olho"));
  const pill = (nome, icone, onclick, cls = "") => h("button", { class: "ct-pill " + cls, type: "button", onclick }, ic(icone), nome);
  const item = (rot, v, cls = "", sub = null) => h("div", { class: cls }, h("span", null, rot), h("b", null, v), sub && h("small", null, sub));
  const grupo = (rot, total, lista, cls) => h("section", { class: "ct-card" }, h("span", { class: "ct-rot" }, rot), h("div", { class: "ct-medio " + cls }, V(total)), ...lista.map(([nome, v]) => h("div", { class: "ct-linha" }, h("span", null, nome), V(v))), lista.length ? null : h("p", { class: "ct-vazio" }, "Nada neste mês."));

  const telas = {
    extrato: ["Extrato", () => extrato({ ui, receitas, lancamentos, mes, diario, importa: () => arquivo.click(), gravar: gravarMov, reabrir: (l) => grava(l, { status: "previsto", pago_em: null }, "Voltou para contas a pagar."), remover: removerMov })],
    contas: ["Contas a pagar", () => [
      emAberto.length ? tabela("Contas a pagar", [["Vence", "c-dia"], ["Descrição", "c-desc"], ["Categoria", "c-cat"], ["Situação", "c-st"], ["Valor", "c-num"], ["", "c-acao"]], [...emAberto].sort((a, b) => (a.dia < b.dia ? -1 : a.dia > b.dia ? 1 : 0)).map((l) => linhaConta(l, !l.id))) : h("p", { class: "ct-vazio" }, "Nenhuma conta em aberto."),
      faltam.length > 1 ? h("button", { class: "ct-pill ct-sob", type: "button", onclick: (e) => lancarPrevistas(e, faltam) }, `Lançar as ${faltam.length} previstas de uma vez`) : null,
      ass.semCotacao.length ? h("p", { class: "ct-rot" }, `Sem cotação agora, fora da soma: ${ass.semCotacao.join(", ")}`) : null], emAberto.length],
    pro: ["Pró-labore", () => [saque({ mes, cfg, pro, saldo, outras, hoje, aprovar, liberado, nomeInicio: cfg.salario_inicio ? nomeMes(C.mesDe(cfg.salario_inicio)) : null,
      transferi: (dia) => grava(pro, { status: "pago", pago_em: dia }, "Pró-labore pago."),
      cancelar: () => confirm("Cancelar a aprovação deste saque?") && grava(pro, { aprovado_em: null }, "Aprovação cancelada.") })], liberado && pro?.status !== "pago" ? 1 : 0],
    assinaturas: ["Assinaturas", () => assinaturas({ subs: subs.filter((s) => s.card === "cinza"), fx, hoje, ui,
      salvar: (s, row) => (s ? muda("subscriptions", s, row, "Assinatura salva.") : sb.from("subscriptions").insert({ card: "cinza", ...row }).then(({ error }) => { if (error) return { ok: false, error: "Não foi possível salvar. Tente de novo." }; toast("Assinatura adicionada."); refresh(); return { ok: true }; })),
      remover: async (s) => { if (!confirm(`Remover "${s.name}"?`)) return false; const r = await muda("subscriptions", s, { archived_at: new Date().toISOString() }, "Assinatura removida."); if (!r.ok) toast(r.error, { kind: "err" }); return r.ok; } })],
    resumo: ["Resumo do mês", () => [h("div", { class: "ct-duas" }, grupo("Entrou", res.entrou, ganhos, "ent"), grupo("Saiu", res.saiu, gastos, ""))]],
    impostos: ["Impostos", () => [h("section", { class: "ct-card ct-medida" },
      h("table", { class: "ct-tab" }, h("thead", null, h("tr", null, h("td", null, "Um mês na meta"), ...["III", "V"].map((a) => h("th", { scope: "col" }, `Anexo ${a}`, a === cfg.anexo ? " (em uso)" : "")))),
        h("tbody", null, linhaT("Faturamento", (x) => V(x.receita)), linhaT("Pró-labore bruto", (x) => V(x.salario, "−")), linhaT("Simples (DAS)", (x) => V(x.imposto, "−")), linhaT("Assinaturas", (x) => V(x.assinaturas, "−")),
          Number(cfg.contador_mensal) > 0 && linhaT("Contador", (x) => V(x.contador, "−")), linhaT("Capital de giro", (x) => V(x.sobra), "tot"))),
      h("p", { class: "ct-rot" }, "Do pró-labore saem ", V(pl.inss), " de INSS e ", V(pl.ir), " de IR."),
      h("p", { class: "ct-rot" }, `Fator R: ${fr.fator == null ? "sem entradas nos últimos 12 meses" : pct(fr.fator)}. Com ${pct(C.FATOR_R_MIN)} ou mais, atividades que dependem dele ficam no Anexo III. São estimativas: pague pelo valor da guia e confirme o anexo com o contador.`)),
      fec.data[0] ? h("section", { class: "ct-card ct-medida" }, h("h2", null, `Fechamento de ${nomeMes(fec.data[0].mes)}`), h("p", { class: "ct-fech" }, fec.data[0].resumo)) : null]],
  };
  const nav = h("nav", { class: "ct-telas", "aria-label": "Seções da conta" }), tela = h("div", { class: "ct-tela" });
  function abreTela(k) {
    ui.tela = telas[k] ? k : "extrato";
    nav.replaceChildren(...Object.entries(telas).map(([id, [nome, , n]]) => h("button", { type: "button", "aria-current": id === ui.tela ? "page" : null, onclick: () => abreTela(id) }, nome, n ? h("i", null, n) : null)));
    tela.replaceChildren(...telas[ui.tela][1]().filter(Boolean)); nav.querySelector("[aria-current=page]")?.scrollIntoView({ block: "nearest", inline: "nearest" });
  }
  abreTela(ui.tela);

  const pagina = h("div", { class: `page ct ${oculto ? OCULTO : ""}` }, arquivo, barra({ cfg, entrou: res.entrou, fases }),
    h("header", { class: "ct-cab" }, h("h1", null, cfg.nome),
      h("nav", { class: "ct-mes", "aria-label": "Mês" }, h("a", { href: `#/contabilidade?mes=${C.somaMes(mes, -1)}`, "aria-label": "Mês anterior" }, "‹"), h("b", null, nomeMes(mes)), h("a", { href: `#/contabilidade?mes=${C.somaMes(mes, 1)}`, "aria-label": "Próximo mês" }, "›")),
      olho, h("button", { class: "ct-olho", type: "button", "aria-label": "Configuração", title: "Configuração", onclick: () => gaveta("Configuração", configForm) }, ic("config"))),
    h("div", { class: "ct-conta" }, h("div", null, h("span", { class: "ct-rot" }, "Saldo da conta PJ hoje"), h("div", { class: `ct-grande ${saldo < 0 ? "neg" : ""}` }, V(saldo))),
      h("div", { class: "ct-pills" }, pill("Nova entrada", "entrou", () => novo("entrada"), "pri"), pill("Nova saída", "saiu", () => novo("saida")))),
    h("div", { class: "ct-faixa" }, item("Entrou no mês", V(res.entrou), "ent"), item("Saiu no mês", V(res.saiu, "−")), item("Falta pagar", V(totalAberto)),
      meta > 0 ? item(falta > 0 ? "Falta para a meta" : "Meta batida", V(falta > 0 ? falta : res.entrou), "", ["de ", V(meta)]) : null),
    nav, tela);
  return pagina;
}
