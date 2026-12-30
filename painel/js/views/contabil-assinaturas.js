import { h } from "../util.js";
import { form, field, input, select } from "../ui.js";
import * as C from "../contabil.js?v=20261228c";
import { V, ic, diaCurto, avatar, tabela, abas, dinheiro, gaveta } from "./contabil-banco.js?v=20261228c";

// Assinaturas da empresa (cartão cinza): logo, dia de cobrança e preço, sempre em real.
const MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"];
const PERIODOS = [["mensal", "Todo mês"], ["trimestral", "A cada 3 meses"], ["semestral", "A cada 6 meses"], ["anual", "Todo ano"]];
const MOEDAS = [["BRL", "Real"], ["USD", "Dólar"], ["EUR", "Euro"], ["GBP", "Libra esterlina"], ["TRY", "Lira turca"], ["EGP", "Libra egípcia"]];
const dominio = (v) => String(v || "").trim().toLowerCase().replace(/^https?:\/\//, "").replace(/[/?#].*$/, "");
const siteOk = (v) => /^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(v);

function logo(s) {
  const d = dominio(s.site); if (!siteOk(d)) return avatar(s.name);
  const caixa = h("i", { class: "ct-logo", "aria-hidden": "true" });
  caixa.append(h("img", { src: `https://www.google.com/s2/favicons?domain=${encodeURIComponent(d)}&sz=128`, alt: "", width: 24, height: 24, loading: "lazy", onerror: () => caixa.replaceWith(avatar(s.name)) }));
  return caixa;
}
const quando = (s) => (s.period === "mensal" ? (s.billing_day ? `Todo dia ${s.billing_day}` : "Sem dia definido")
  : s.billing_month ? (s.billing_day ? `${s.billing_day} de ${MESES[s.billing_month - 1]}` : `Em ${MESES[s.billing_month - 1]}`) : "Sem mês definido");

export function assinaturas({ subs, fx, hoje, ui, salvar, remover }) {
  const real = (s) => C.emReal(s, fx.r), soma = (l) => l.reduce((n, s) => n + (real(s) || 0), 0);
  const mensais = subs.filter((s) => s.period === "mensal"), longas = subs.filter((s) => s.period !== "mensal");
  const media = subs.reduce((n, s) => n + (real(s) || 0) / C.PER[s.period], 0), sem = subs.filter((s) => real(s) == null);
  const prox = subs.map((s) => [C.proximaCobranca(s, hoje), s]).filter(([d]) => d).sort((a, b) => (a[0] < b[0] ? -1 : 1));

  const abre = (s) => gaveta(s ? s.name : "Nova assinatura", (fechar) => form(async (fd) => {
    const amount = C.num(fd.get("amount")), name = fd.get("name").trim(), site = dominio(fd.get("site")), period = fd.get("period"), mes = +fd.get("billing_month") || null, dia = +fd.get("billing_day") || null;
    if (!name || !(amount > 0)) return { ok: false, error: "Preencha o nome e um preço maior que zero." };
    if (site && !siteOk(site)) return { ok: false, error: "Escreva o site assim: canva.com" };
    if (period !== "mensal" && !mes) return { ok: false, error: "Escolha o mês da cobrança." };
    const r = await salvar(s, { name, site: site || null, amount, currency: fd.get("currency"), period, billing_day: dia, billing_month: period === "mensal" ? null : mes }); if (r.ok) fechar(); return r;
  }, { reset: false, okText: "" },
    s ? h("div", { class: "ct-assin" }, logo(s), h("div", { class: "ct-medio" }, real(s) == null ? "Sem cotação" : V(real(s)))) : null,
    field("Nome", input("name", { value: s?.name || "", maxlength: 60, required: true, placeholder: "Ex.: Canva" })),
    field("Site (para buscar o logo)", input("site", { value: s?.site || "", maxlength: 80, placeholder: "canva.com" })),
    h("div", { class: "grid2" }, field("Preço", dinheiro("amount", s?.amount, { required: true })), field("Moeda da cobrança", select("currency", MOEDAS, s?.currency || "BRL"))),
    field("Repete", select("period", PERIODOS, s?.period || "mensal")),
    h("div", { class: "grid2" }, field("Dia da cobrança", input("billing_day", { type: "number", min: 1, max: 31, value: s?.billing_day || "" })), field("Mês (se não for mensal)", select("billing_month", [["", "Nenhum"], ...MESES.map((m, i) => [String(i + 1), m])], String(s?.billing_month || "")))),
    h("div", { class: "ct-acoes" }, h("button", { class: "btn", type: "submit" }, s ? "Salvar" : "Adicionar"),
      s?.site && siteOk(dominio(s.site)) ? h("a", { class: "btn btn-ghost", href: `https://${dominio(s.site)}`, target: "_blank", rel: "noopener noreferrer" }, ic("site"), "Abrir site") : null,
      s ? h("button", { class: "btn btn-ghost ct-perigo", type: "button", onclick: async () => { if (await remover(s)) fechar(); } }, "Remover") : null)));

  const linha = (s) => { const d = C.proximaCobranca(s, hoje), v = real(s);
    return h("tr", null, h("td", { class: "c-desc" }, h("div", null, logo(s), h("span", null, h("b", null, s.name), h("small", null, quando(s))))),
      h("td", { class: "c-cat" }, quando(s)), h("td", { class: "c-st" }, d ? diaCurto(d) : "…"), h("td", { class: "c-num" }, v == null ? "Sem cotação" : V(v)),
      h("td", { class: "c-acao" }, h("button", { class: "ct-bt", type: "button", "aria-label": `Editar ${s.name}`, onclick: () => abre(s) }, "Editar"))); };
  const ordem = (a, b) => (a.billing_month || 0) - (b.billing_month || 0) || (a.billing_day || 99) - (b.billing_day || 99) || a.name.localeCompare(b.name);
  const grupo = (nome, sufixo, l) => l.length ? h("section", { class: "ct-grupo" }, h("header", null, h("h2", null, nome), h("span", { class: "ct-rot" }, V(soma(l)), sufixo)),
    tabela(nome, [["Assinatura", "c-desc"], ["Cobrança", "c-cat"], ["Próxima", "c-st"], ["Preço", "c-num"], ["", "c-acao"]], [...l].sort(ordem).map(linha))) : null;

  const seg = h("div"), corpo = h("div"), item = (rot, v, sub) => h("div", null, h("span", null, rot), h("b", null, v), sub && h("small", null, sub));
  const pinta = () => {
    const f = ui.assin || "tudo";
    seg.replaceChildren(abas("Filtrar assinaturas", [["tudo", `Todas (${subs.length})`], ["mes", "Mensais"], ["ano", "Anuais"]], f, (k) => { ui.assin = k; pinta(); }));
    const g = [f !== "ano" && grupo("Mensais", " por mês", mensais), f !== "mes" && grupo(longas.every((s) => s.period === "anual") ? "Anuais" : "Anuais e outras", " no total", longas)].filter(Boolean);
    corpo.replaceChildren(...(g.length ? g : [h("p", { class: "ct-vazio" }, "Nenhuma assinatura aqui.")]));
  };
  pinta();
  return [h("div", { class: "ct-filtros" }, seg, h("button", { class: "ct-pill ct-dir", type: "button", onclick: () => abre(null) }, ic("mais"), "Nova assinatura")),
    subs.length ? h("div", { class: "ct-faixa ct-faixa2" }, item("Mensais", V(soma(mensais)), "por mês"), item("Média com os anuais", V(media), "por mês"), item("Total em um ano", V(media * 12)),
      prox[0] ? item("Próxima cobrança", prox[0][1].name, `${diaCurto(prox[0][0])}`) : null) : null, corpo,
    sem.length ? h("p", { class: "ct-aviso" }, `Sem cotação agora, fora da soma: ${sem.map((s) => s.name).join(", ")}`) : subs.some((s) => s.currency !== "BRL") ? h("p", { class: "ct-rot" }, "Cobranças em moeda estrangeira são convertidas pela cotação do dia. O valor da fatura pode variar com IOF e taxa do cartão.") : null];
}
