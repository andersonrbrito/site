import { h, fmtDate, addDaysISO } from "../util.js";
import { toast, form, field, input, select } from "../ui.js";
import * as C from "../contabil.js?v=20261228c";

// Peças da ContabilidadE_ no formato de internet banking: barra da meta, gaveta, lançar, extrato, importar e saque.
const NS = "http://www.w3.org/2000/svg";
const s = (tag, props, ...kids) => { const el = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(props)) el.setAttribute(k, v); el.append(...kids.filter(Boolean)); return el; };
const IC = { entrou: "M17 7 7 17M7 9v8h8", saiu: "M7 17 17 7M9 7h8v8", importar: "M12 4v11M7.5 10.5 12 15l4.5-4.5M4 20h16", olho: "M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z", pessoa: "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 20a8 8 0 0 1 16 0", config: "M4 7h10M18 7h2M4 17h2M10 17h10M16 4.5v5M8 14.5v5", fechar: "M6 6l12 12M18 6 6 18", mais: "M12 5v14M5 12h14", site: "M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5", busca: "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-4.5-4.5" };
export const ic = (n) => s("svg", { viewBox: "0 0 24 24", width: 18, height: 18, fill: "none", stroke: "currentColor", "stroke-width": 1.8, "stroke-linecap": "round", "stroke-linejoin": "round", "aria-hidden": "true" }, s("path", { d: IC[n] }));
export const brl = (v) => Number(v).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
export const V = (v, sinal = "") => { const [int, cent] = brl(v).split(","); return h("span", { class: "ct-v" }, sinal + int, h("small", null, "," + cent)); };
export const dinheiro = (name, v, o = {}) => input(name, { type: "text", inputmode: "decimal", autocomplete: "off", value: v == null ? "" : String(v).replace(".", ","), placeholder: "0,00", ...o });
export const card = (titulo, extra, ...k) => h("section", { class: "ct-card" }, h("header", { class: "ct-hd" }, h("h2", null, titulo), extra), ...k);
/** "28 dez", curto para caber na coluna. */
export const diaCurto = (iso) => new Date(iso + "T12:00:00Z").toLocaleDateString("pt-BR", { day: "2-digit", month: "short", timeZone: "UTC" }).replace(" de ", " ").replace(".", "");
const SAIDAS = Object.entries(C.CATS).filter(([k]) => k !== "pro_labore"), ENTRADAS = Object.entries(C.TIPOS);
const sigla = (nome) => { const p = nome.replace(/[^\p{L}\p{N} ]/gu, " ").trim().split(/\s+/); return ((p[0]?.[0] || "") + (p[1]?.[0] || p[0]?.[1] || "")).toUpperCase(); };
export const avatar = (nome, ent) => h("i", { class: `ct-ico ${ent ? "ent" : ""}`, "aria-hidden": "true" }, sigla(nome));
/** Tabela no padrão de extrato: colunas = [título, classe]; cada linha é um <tr>. */
export const tabela = (rot, colunas, linhas) => h("table", { class: "ct-ext", "aria-label": rot }, h("thead", null, h("tr", null, ...colunas.map(([t, c]) => h("th", { scope: "col", class: c }, t)))), h("tbody", null, ...linhas));
export const abas = (rot, ops, atual, muda) => h("div", { class: "ct-abas", role: "group", "aria-label": rot }, ...ops.map(([k, t]) => h("button", { type: "button", "aria-pressed": String(k === atual), onclick: () => muda(k) }, t)));

/** Barra fina no topo do cabeçalho: quanto da meta do mês já entrou, com marcador no ponto atual. */
export function barra({ cfg, entrou, fases }) {
  const meta = Number(cfg.meta_mensal); if (!(meta > 0)) return null;
  const real = (entrou / meta) * 100, p = Math.max(0, Math.min(100, real)), txt = `${Math.floor(real)}% da meta`;
  return h("div", { class: "ct-barra", role: "progressbar", "aria-label": "Meta de faturamento do mês", "aria-valuemin": 0, "aria-valuemax": 100, "aria-valuenow": Math.floor(p), "aria-valuetext": txt },
    h("i", { style: { width: `${p}%` } }), ...fases.filter((f) => f.id !== "meta" && f.valor < meta).map((f) => h("em", { title: `${f.nome}: ${brl(f.valor)}`, style: { left: `${(f.valor / meta) * 100}%` } })),
    h("b", { style: { left: `clamp(48px, ${p}%, calc(100% - 48px))` } }, txt), h("u", { style: { left: `${p}%` } }));
}

/** Gaveta à direita, usada para lançar, editar, pagar e configurar. */
export function gaveta(titulo, monta) {
  const dlg = h("dialog", { class: "ct-dlg ct-gav", "aria-label": titulo }), fechar = () => dlg.close();
  dlg.append(h("header", { class: "ct-hd" }, h("h2", null, titulo), h("button", { class: "ct-olho", type: "button", "aria-label": "Fechar", onclick: fechar }, ic("fechar"))), h("div", { class: "ct-gav-c" }, monta(fechar)));
  dlg.addEventListener("click", (e) => { if (e.target === dlg) fechar(); });
  addEventListener("hashchange", fechar); dlg.addEventListener("close", () => { removeEventListener("hashchange", fechar); dlg.remove(); });
  document.body.append(dlg); dlg.showModal(); return dlg;
}

/** Novo lançamento: entrada ou saída, valor, categoria, data e situação. */
export function lancar({ tipo, diaPadrao, salvar }) {
  gaveta("Novo lançamento", (fechar) => {
    const caixa = h("div");
    const monta = (guardar) => {
      const ent = tipo !== "saida", antes = guardar ? new FormData(caixa.querySelector("form")) : null, cats = ent ? ENTRADAS : SAIDAS;
      const valor = dinheiro("valor", null, { class: "ct-vinput", "aria-label": "Valor em reais", required: true, autofocus: true });
      const desc = input("descricao", { maxlength: 200, placeholder: ent ? "Ex.: Cliente X, pack de vídeos" : "Ex.: HD externo", required: true });
      if (antes) { valor.value = antes.get("valor"); desc.value = antes.get("descricao"); }
      caixa.replaceChildren(abas("Tipo de lançamento", [["entrada", "Entrada"], ["saida", "Saída"]], ent ? "entrada" : "saida", (k) => { tipo = k; monta(true); }),
        form(async (fd) => {
          const v = C.num(fd.get("valor")), descricao = fd.get("descricao").trim(), dia = fd.get("dia");
          if (!(v > 0)) return { ok: false, error: "Informe um valor maior que zero." };
          if (!descricao || !dia) return { ok: false, error: "Preencha a descrição e a data." };
          const r = await salvar({ entrada: ent, valor: v, descricao, dia, categoria: fd.get("categoria"), pago: fd.get("situacao") !== "previsto" }); if (r.ok) fechar(); return r;
        }, { okText: "" },
          h("label", { class: "ct-valorzao" }, h("span", null, "R$"), valor),
          field(ent ? "De quem ou do quê" : "Com o quê", desc),
          h("fieldset", { class: "ct-cats" }, h("legend", null, "Categoria"), ...cats.map(([k, t], i) => h("label", null, h("input", { type: "radio", name: "categoria", value: k, checked: ent ? i === 0 : k === "ferramenta" }), h("span", null, t)))),
          h("div", { class: "grid2" }, field("Data", input("dia", { type: "date", value: antes?.get("dia") || diaPadrao, required: true })), ent ? null : field("Situação", select("situacao", [["pago", "Já paguei"], ["previsto", "Vou pagar"]], "pago"))),
          h("button", { class: "btn ct-largo", type: "submit" }, ent ? "Lançar entrada" : "Lançar saída")));
    };
    monta(false); return caixa;
  });
}

/** Extrato do mês em tabela: entradas e saídas pagas. A categoria muda na própria linha; clicar na linha abre a edição. */
export function extrato({ ui, receitas, lancamentos, mes, diario, gravar, reabrir, remover, importa }) {
  const todas = [...receitas.filter((r) => C.mesDe(r.dia) === mes).map((r) => ({ r, ent: true, dia: r.dia, cat: r.tipo, nome: C.TIPOS[r.tipo] || r.tipo })),
    ...lancamentos.filter((l) => l.status === "pago" && C.mesDe(l.pago_em) === mes).map((l) => ({ r: l, ent: false, dia: l.pago_em, cat: l.categoria, nome: C.CATS[l.categoria] }))].sort((a, b) => (a.dia < b.dia ? 1 : a.dia > b.dia ? -1 : 0));
  const saldos = new Map(diario.map((d) => [d.dia, d.total])), corpo = h("div"), seg = h("div");
  const editar = (x) => gaveta(x.ent ? "Entrada" : "Saída", (fechar) => { const pl = x.cat === "pro_labore";
    return form(async (fd) => {
      const valor = C.num(fd.get("valor")), descricao = fd.get("descricao").trim(), dia = fd.get("dia");
      if (!(valor > 0) || !descricao || !dia) return { ok: false, error: "Confira descrição, valor e data." };
      const r = await gravar(x, { valor, descricao, dia, categoria: fd.get("categoria") }); if (r.ok) fechar(); return r;
    }, { reset: false, okText: "" }, h("div", { class: "ct-medio" }, V(x.r.valor, x.ent ? "+ " : "− ")), x.r.banco_id ? h("p", { class: "ct-rot" }, "Veio do extrato do banco.") : null,
      ...(pl ? [h("p", { class: "ct-rot" }, `Pago em ${fmtDate(x.dia, false)} Para mudar o valor do pró-labore, volte para a pagar e aprove o saque de novo.`)] : [
        field("Descrição", input("descricao", { value: x.r.descricao, maxlength: 200 })),
        h("div", { class: "grid2" }, field("Valor", dinheiro("valor", x.r.valor)), field("Data", input("dia", { type: "date", value: x.dia }))),
        field("Categoria", select("categoria", x.ent ? ENTRADAS : SAIDAS, x.cat))]),
      h("div", { class: "ct-acoes" }, pl ? null : h("button", { class: "btn", type: "submit" }, "Salvar"), x.ent ? null : h("button", { class: "btn btn-ghost", type: "button", onclick: () => { fechar(); reabrir(x.r); } }, "Voltar para a pagar"), h("button", { class: "btn btn-ghost ct-perigo", type: "button", onclick: () => { fechar(); remover(x); } }, "Remover")));
  });
  const linha = (x, primeira) => {
    const cat = x.cat === "pro_labore" ? h("span", null, x.nome) : select("categoria", x.ent ? ENTRADAS : SAIDAS, x.cat, { "aria-label": `Categoria de ${x.r.descricao}`, onchange: async (e) => {
      const el = e.target; el.disabled = true; const r = await gravar(x, { valor: x.r.valor, descricao: x.r.descricao, dia: x.dia, categoria: el.value }); if (!r.ok) { el.disabled = false; el.value = x.cat; toast(r.error, { kind: "err" }); } } });
    return h("tr", { class: "abre", onclick: (e) => { if (!e.target.closest("select")) editar(x); } }, h("td", { class: "c-dia" }, diaCurto(x.dia)),
      h("td", { class: "c-desc" }, h("button", { type: "button" }, avatar(x.r.descricao, x.ent), h("span", null, h("b", null, x.r.descricao), h("small", null, `${diaCurto(x.dia)} · ${x.nome}`)))),
      h("td", { class: "c-cat" }, cat), h("td", { class: `c-num ${x.ent ? "ent" : ""}` }, V(x.r.valor, x.ent ? "" : "−")), h("td", { class: "c-num c-saldo" }, primeira && saldos.has(x.dia) ? V(saldos.get(x.dia)) : ""));
  };
  const pinta = () => {
    const q = (ui.busca || "").toLowerCase(), l = todas.filter((x) => (ui.aba === "ent" ? x.ent : ui.aba === "sai" ? !x.ent : true) && (!q || `${x.r.descricao} ${x.nome}`.toLowerCase().includes(q)));
    seg.replaceChildren(abas("Filtrar extrato", [["tudo", "Tudo"], ["ent", "Entradas"], ["sai", "Saídas"]], ui.aba || "tudo", (k) => { ui.aba = k; pinta(); }));
    corpo.replaceChildren(l.length ? tabela("Extrato do mês", [["Data", "c-dia"], ["Descrição", "c-desc"], ["Categoria", "c-cat"], ["Valor", "c-num"], ["Saldo do dia", "c-num c-saldo"]], l.map((x, i) => linha(x, x.dia !== l[i - 1]?.dia)))
      : h("p", { class: "ct-vazio" }, todas.length ? "Nada encontrado com esse filtro." : "Nenhuma movimentação neste mês. Lance uma entrada ou uma saída, ou importe o extrato do banco."));
  };
  const busca = h("input", { class: "input", type: "search", placeholder: "Buscar por nome ou categoria", "aria-label": "Buscar no extrato", value: ui.busca || "", oninput: (e) => { ui.busca = e.target.value; pinta(); } });
  pinta(); return [h("div", { class: "ct-filtros" }, seg, busca, h("button", { class: "ct-txt", type: "button", "aria-label": "Importar extrato", onclick: importa }, ic("importar"), h("span", null, "Importar extrato"))), corpo];
}

/** Abre o arquivo do banco, mostra o que será lançado e só grava depois da confirmação. */
export async function importar(arquivo, { receitas, lancamentos, aplicar }) {
  let ext;
  try { const b = await arquivo.arrayBuffer(); let t; try { t = new TextDecoder("utf-8", { fatal: true }).decode(b); } catch { t = new TextDecoder("windows-1252").decode(b); } ext = C.lerExtrato(t); }
  catch (e) { return toast(/reconhecido|Nenhuma/.test(e.message) ? e.message : "Não foi possível ler esse arquivo.", { kind: "err" }); }
  const itens = C.conciliar(ext.itens, { receitas, lancamentos }), novos = itens.filter((i) => i.acao !== "repetida"), repetidas = itens.length - novos.length;
  const fechar = () => { dlg.close(); };
  const botao = h("button", { class: "btn", type: "button" }), msg = h("p", { class: "small", role: "status" });
  const linhas = novos.map((i) => {
    const ck = h("input", { type: "checkbox", checked: i.acao !== "interna", "aria-label": `Importar ${i.descricao}` }), sel = i.acao === "liga" ? null : select("categoria", i.entrada ? ENTRADAS : SAIDAS, i.categoria, { "aria-label": `Categoria de ${i.descricao}` });
    ck.addEventListener("change", conta); i.ck = ck; i.sel = sel;
    return h("li", null, ck, h("span", { class: "ct-desc" }, h("b", null, i.descricao), h("small", null, fmtDate(i.dia, false), i.acao === "liga" ? (i.alvo.status === "previsto" ? ` · dá baixa em "${i.alvo.descricao}"` : ` · já lançada como "${i.alvo.descricao}"`) : i.acao === "interna" ? " · guardado no próprio banco, não é gasto nem ganho" : "")), sel, h("span", { class: `ct-num ${i.entrada ? "ent" : ""}` }, V(i.valor, i.entrada ? "+ " : "− ")));
  });
  function conta() { const n = novos.filter((i) => i.ck.checked).length; botao.textContent = n === 1 ? "Importar 1 movimentação" : `Importar ${n} movimentações`; botao.disabled = !n; }
  const dlg = h("dialog", { class: "ct-dlg", "aria-label": "Importar extrato" },
    h("header", { class: "ct-hd" }, h("div", null, h("h2", null, "Importar extrato"), h("p", { class: "ct-rot" }, `${arquivo.name} · ${fmtDate(ext.itens.at(-1).dia, false)} a ${fmtDate(ext.itens[0].dia, false)}`)), h("button", { class: "btn btn-ghost btn-sm", type: "button", onclick: fechar }, "Fechar")),
    novos.length ? h("ul", { class: "ct-imp" }, ...linhas) : h("p", { class: "ct-vazio" }, "Tudo desse arquivo já estava lançado."),
    h("footer", null, h("p", { class: "ct-rot" }, [repetidas ? `${repetidas} já importadas antes, puladas.` : "", ext.ignoradas ? `${ext.ignoradas} linhas sem data ou valor, puladas.` : "", ext.saldo != null ? `Saldo no banco: ${brl(ext.saldo)}${ext.saldoEm ? ` em ${fmtDate(ext.saldoEm, false)}` : ""}` : ""].filter(Boolean).join(" ")), msg, novos.length ? botao : null));
  botao.addEventListener("click", async () => {
    const vai = novos.filter((i) => i.ck.checked).map((i) => ({ ...i, categoria: i.sel?.value })); botao.disabled = true; dlg.querySelectorAll("li input, li select").forEach((x) => (x.disabled = true));
    const r = await aplicar(vai, (n) => { msg.textContent = `Importando ${n} de ${vai.length}…`; });
    fechar(); toast(r.falhas ? `${r.ok} importadas e ${r.falhas} com erro. Importe o mesmo arquivo de novo: nada duplica.` : r.ok === 1 ? "1 movimentação importada." : `${r.ok} movimentações importadas.`, r.falhas ? { kind: "err" } : {}); r.fim();
  });
  dlg.addEventListener("close", () => dlg.remove()); conta(); document.body.append(dlg); dlg.showModal();
}

/** Saque do pró-labore: só o Anderson aprova. */
export function saque({ mes, cfg, pro, saldo, outras, hoje, aprovar, transferi, cancelar, liberado, nomeInicio }) {
  const caixa = (st, ...k) => { const p = card("Pró-labore", h("span", { class: `ct-st ${st === "Pago" ? "ok" : ""}` }, st), ...k); p.id = "ct-saque"; return p; };
  const linha = (rot, v, cls = "") => h("div", { class: "ct-linha " + cls }, h("span", null, rot), v);
  if (pro?.status === "pago") return caixa("Pago", h("div", { class: "ct-medio" }, V(pro.valor)), h("p", { class: "ct-rot" }, `Transferido em ${fmtDate(pro.pago_em, false)}, bruto de `, V(pro.valor_bruto ?? pro.valor)));
  if (pro?.aprovado_em) return caixa("Aprovado", h("div", { class: "ct-medio" }, V(pro.valor)), h("p", { class: "ct-rot" }, `Saque em ${fmtDate(pro.dia, false)} Transfira no app do banco e confirme aqui.`),
    form(async (fd) => { if (!fd.get("dia")) return { ok: false, error: "Informe a data da transferência." }; await transferi(fd.get("dia")); return { ok: true, message: "" }; }, { reset: false },
      field("Data da transferência", input("dia", { type: "date", value: hoje, required: true })), h("div", { class: "ct-acoes" }, h("button", { class: "btn", type: "submit" }, "Já transferi"), h("button", { class: "btn btn-ghost", type: "button", onclick: cancelar }, "Cancelar aprovação"))));
  if (!liberado) return caixa("Bloqueado", h("p", { class: "ct-rot" }, nomeInicio ? `Começa em ${nomeInicio}, todo dia ${cfg.salario_dia}, com bruto de ${brl(cfg.salario_bruto)}.` : "Defina o valor e o primeiro mês na Configuração."));

  const padrao = pro?.dia || `${mes}-${String(cfg.salario_dia).padStart(2, "0")}`, diaSaque = C.mesDe(hoje) === mes && padrao < hoje ? hoje : padrao; // dia do salário já passou: sugere hoje
  const bruto = dinheiro("bruto", pro?.valor_bruto ?? cfg.salario_bruto, { required: true }), conta = h("div", { "aria-live": "polite" });
  const calc = () => {
    const v = C.num(bruto.value); if (!(v > 0)) return conta.replaceChildren(h("p", { class: "ct-rot" }, "Digite um valor maior que zero."));
    const p = C.proLabore(v, cfg), livre = saldo - p.liquido - outras;
    conta.replaceChildren(linha("INSS", V(p.inss, "− ")), linha("Imposto de renda", V(p.ir, "− ")), linha("Você recebe", V(p.liquido), "tot"), linha("Sobra na conta depois de tudo", V(livre), livre < 0 ? "neg" : ""),
      ...(livre < 0 ? [h("p", { class: "ct-aviso" }, "O saldo de hoje não cobre o saque e as outras contas do mês.")] : []));
  };
  bruto.addEventListener("input", calc); calc();
  return caixa("Aguardando aprovação", form(async (fd) => {
    const v = C.num(fd.get("bruto")), dia = fd.get("dia");
    if (!(v > 0) || !dia) return { ok: false, error: "Confira o valor e a data." };
    if (C.mesDe(dia) !== mes) return { ok: false, error: "A data precisa ser dentro deste mês." };
    if (!fd.get("conferi")) return { ok: false, error: "Marque que conferiu o saldo da conta." };
    return aprovar({ bruto: v, dia });
  }, { reset: false, okText: "" },
    h("div", { class: "grid2" }, field("Valor bruto", bruto), field("Data do saque", input("dia", { type: "date", value: diaSaque, min: `${mes}-01`, max: addDaysISO(C.somaMes(mes, 1) + "-01", -1), required: true }))),
    conta, h("label", { class: "ct-check" }, h("input", { type: "checkbox", name: "conferi" }), "Conferi o saldo no app do banco"), h("button", { class: "btn ct-largo", type: "submit" }, "Aprovar saque")));
}
