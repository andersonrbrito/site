// Contas da ContabilidadE_: funções puras, usadas pela tela e pelo agente (tools/contabilidade.mjs).
// São estimativas para planejar o mês. O valor oficial é sempre o da guia gerada pelo contador.
import { addDaysISO } from "./util.js";

export const PER = { mensal: 1, trimestral: 3, semestral: 6, anual: 12 };
export const CATS = { pro_labore: "Pró-labore", inss_irrf: "INSS e IR", das: "Simples (DAS)", contador: "Contador", assinaturas: "Assinaturas", ferramenta: "Ferramenta", equipamento: "Equipamento", freelancer: "Freelancer", anuncio: "Anúncio", lucro: "Retirada de lucro", outro: "Outro" };
export const FATOR_R_MIN = 0.28;

const r2 = (v) => Math.round((v + Number.EPSILON) * 100) / 100;
const soma = (l, f) => r2(l.reduce((n, x) => n + Number(f(x) || 0), 0));

// Tabela mensal do IRRF de 2026 (limite, alíquota, parcela a deduzir). Conferir todo janeiro.
const IRRF = [[2428.8, 0, 0], [2826.65, 0.075, 182.16], [3751.05, 0.15, 394.16], [4664.68, 0.225, 675.49], [Infinity, 0.275, 908.73]];
const DESC_SIMPLIFICADO = 607.2;

export function proLabore(bruto, { inss_pct = 11, inss_teto = 8475.55 } = {}) {
  bruto = Number(bruto) || 0;
  const inss = r2(Math.min(bruto, Number(inss_teto)) * Number(inss_pct) / 100);
  const base = Math.max(0, bruto - Math.max(inss, DESC_SIMPLIFICADO));
  const [, aliq, ded] = IRRF.find(([lim]) => base <= lim);
  let ir = Math.max(0, base * aliq - ded);
  // Redução da Lei 15.270/2025: zera até R$ 5.000 e diminui aos poucos até R$ 7.350.
  if (bruto <= 5000) ir = 0; else if (bruto <= 7350) ir = Math.max(0, ir - (978.62 - 0.133145 * bruto));
  ir = r2(ir);
  return { bruto: r2(bruto), inss, ir, retido: r2(inss + ir), liquido: r2(bruto - inss - ir) };
}

export const aliquota = (cfg, anexo = cfg.anexo) => Number(anexo === "V" ? cfg.aliquota_v : cfg.aliquota_iii);
export const das = (receita, cfg, anexo) => r2(receita * aliquota(cfg, anexo) / 100);

export const mesDe = (iso) => iso.slice(0, 7);
export function somaMes(mes, n) { const [y, m] = mes.split("-").map(Number); return new Date(Date.UTC(y, m - 1 + n, 1)).toISOString().slice(0, 7); }
const diaDo = (mes, d) => `${mes}-${String(d).padStart(2, "0")}`;
// Fim de semana: o DAS passa para o próximo dia útil; o DARF de INSS e IR é antecipado. Feriado não entra na conta.
export function diaUtil(iso, passo) { let d = iso; while ([0, 6].includes(new Date(d + "T00:00:00Z").getUTCDay())) d = addDaysISO(d, passo); return d; }

/** Assinaturas da empresa em um mês, na média mensal. semCotacao lista as que ficaram fora por falta de câmbio. */
export function assinaturasDoMes(subs, mes, fx = { BRL: 1 }) {
  const ativas = subs.filter((s) => s.card === "cinza" && !s.archived_at && (!s.starts_on || mesDe(s.starts_on) <= mes));
  const semCotacao = ativas.filter((s) => s.currency !== "BRL" && !fx[s.currency]).map((s) => s.name);
  const total = soma(ativas, (s) => (s.currency === "BRL" ? Number(s.amount) : fx[s.currency] ? Number(s.amount) / fx[s.currency] : 0) / PER[s.period]);
  return { total, semCotacao, qtd: ativas.length };
}

/** Preço da assinatura em real, ou null se faltar a cotação da moeda. */
export const emReal = (s, fx = { BRL: 1 }) => (s.currency === "BRL" ? r2(Number(s.amount)) : fx[s.currency] ? r2(Number(s.amount) / fx[s.currency]) : null);
/** Dia em que a assinatura cobra dentro do mês, ou null se não cobra nele. Dia 30 em fevereiro vira o último dia. */
export function cobraEm(s, mes) {
  const [y, m] = mes.split("-").map(Number), n = PER[s.period];
  if (n > 1 && s.billing_month && (((m - s.billing_month) % n) + n) % n !== 0) return null;
  const dia = diaDo(mes, Math.min(s.billing_day || 1, new Date(Date.UTC(y, m, 0)).getUTCDate()));
  return s.starts_on && dia < s.starts_on ? null : dia;
}
/** Próxima cobrança a partir de hoje, ou null quando o dia (ou o mês, nos planos longos) não foi informado. */
export function proximaCobranca(s, hoje) {
  if (!s.billing_day || (PER[s.period] > 1 && !s.billing_month)) return null;
  const ini = [hoje, s.starts_on || hoje].sort()[1];
  for (let i = 0; i <= 12; i++) { const d = cobraEm(s, somaMes(mesDe(ini), i)); if (d && d >= ini) return d; }
  return null;
}
/** Assinaturas que cobram de verdade no mês: o plano anual entra inteiro no mês dele. Sem mês informado, entra pela média. */
export function cobrancasDoMes(subs, mes, fx) {
  const l = subs.filter((s) => s.card === "cinza" && !s.archived_at && cobraEm(s, mes));
  return { total: soma(l, (s) => emReal(s, fx) / (PER[s.period] > 1 && !s.billing_month ? PER[s.period] : 1)), semCotacao: l.filter((s) => emReal(s, fx) == null).map((s) => s.name), qtd: l.length };
}

export const receitaDoMes = (receitas, mes) => soma(receitas.filter((r) => mesDe(r.dia) === mes), (r) => r.valor);
export const temSalario = (cfg, mes) => Number(cfg.salario_bruto) > 0 && !!cfg.salario_inicio && mes >= mesDe(cfg.salario_inicio);

/** Mês padrão: o que sobra quando a empresa fatura a meta e todos os custos fixos estão ativos. */
export function mesPadrao(cfg, assinaturas, anexo = cfg.anexo, receita = Number(cfg.meta_mensal)) {
  const imposto = das(receita, cfg, anexo), salario = Number(cfg.salario_bruto), contador = Number(cfg.contador_mensal);
  return { receita: r2(receita), salario: r2(salario), imposto, assinaturas, contador, sobra: r2(receita - salario - imposto - assinaturas - contador) };
}

/** Contas fixas que vencem no mês. O DAS e o INSS/IR são sempre do mês anterior. */
export function contasDoMes(mes, { cfg, subs = [], receitas = [], lancamentos = [], fx, mesAtual }) {
  const ant = somaMes(mes, -1), out = [];
  const add = (cat, chave, dia, descricao, valor, extra = {}) => { if (valor > 0) out.push({ chave: `${chave}-${mes}`, dia, categoria: cat, descricao, valor, ...extra }); };
  const pl = proLabore(cfg.salario_bruto, cfg);
  if (temSalario(cfg, mes)) add("pro_labore", "pro-labore", diaDo(mes, cfg.salario_dia), "Pró-labore (líquido)", pl.liquido, { valor_bruto: pl.bruto });
  // INSS e IR seguem o saque aprovado do mês anterior, se o valor dele foi diferente do padrão.
  const saque = lancamentos.find((l) => l.chave === `pro-labore-${ant}` && !l.archived_at && l.aprovado_em && l.valor_bruto != null);
  if (saque || temSalario(cfg, ant)) add("inss_irrf", "inss-irrf", diaUtil(diaDo(mes, 20), -1), "INSS e IR retidos do pró-labore", saque ? proLabore(saque.valor_bruto, cfg).retido : pl.retido);
  // Mês anterior ainda aberto: estima pela meta, se ela for maior que o recebido até agora.
  const real = receitaDoMes(receitas, ant), estimado = ant >= mesAtual && Number(cfg.meta_mensal) > real;
  const base = estimado ? Number(cfg.meta_mensal) : real;
  add("das", "das", diaUtil(diaDo(mes, 20), 1), `Simples (DAS) de ${ant.split("-").reverse().join("/")}`, das(base, cfg), { nota: `${aliquota(cfg).toLocaleString("pt-BR")}% sobre ${estimado ? "a meta" : "o recebido"} (Anexo ${cfg.anexo})` });
  add("contador", "contador", diaDo(mes, cfg.fatura_dia), "Contador", r2(Number(cfg.contador_mensal)));
  const a = cobrancasDoMes(subs, mes, fx);
  add("assinaturas", "assinaturas", diaDo(mes, cfg.fatura_dia), `Assinaturas da empresa (${a.qtd})`, a.total, a.semCotacao.length ? { nota: `Sem cotação: ${a.semCotacao.join(", ")}`.slice(0, 500) } : {});
  return out;
}

/** Fator R do mês: pró-labore bruto pago ÷ receita, nos 12 meses anteriores. null quando não há receita lançada. */
export function fatorR(mes, lancamentos, receitas) {
  const de = somaMes(mes, -12), dentro = (iso) => iso && mesDe(iso) >= de && mesDe(iso) < mes;
  const folha = soma(lancamentos.filter((l) => l.categoria === "pro_labore" && l.status === "pago" && dentro(l.pago_em)), (l) => l.valor_bruto ?? l.valor);
  const receita = soma(receitas.filter((r) => dentro(r.dia)), (r) => r.valor);
  return { folha, receita, fator: receita > 0 ? folha / receita : null };
}

/** Caixa em uma data: saldo informado + entradas − contas pagas desde então. */
export function caixa(cfg, lancamentos, receitas, ate) {
  const vale = (iso) => iso && iso >= cfg.caixa_desde && iso <= ate;
  return r2(Number(cfg.caixa_inicial) + soma(receitas.filter((r) => vale(r.dia)), (r) => r.valor) - soma(lancamentos.filter((l) => l.status === "pago" && vale(l.pago_em)), (l) => l.valor));
}

/** Resultado do mês em regime de caixa: o que entrou, o que saiu e o que ainda vence. */
export function resumoMes(mes, { cfg, lancamentos, receitas }) {
  const entrou = receitaDoMes(receitas, mes);
  const saiu = soma(lancamentos.filter((l) => l.status === "pago" && mesDe(l.pago_em) === mes), (l) => l.valor);
  const aPagar = soma(lancamentos.filter((l) => l.status === "previsto" && mesDe(l.dia) === mes), (l) => l.valor);
  const meta = Number(cfg.meta_mensal);
  return { mes, entrou, saiu, aPagar, resultado: r2(entrou - saiu), sobraPrevista: r2(entrou - saiu - aPagar), falta: r2(Math.max(0, meta - entrou)), pct: meta > 0 ? entrou / meta : null };
}

/** Fases do mês: quanto a empresa precisa faturar para pagar as contas, depois o pró-labore, e a meta. O DAS já entra na conta. */
export function fases(mes, cfg, assinaturas) {
  const k = 1 - aliquota(cfg) / 100, fixos = assinaturas + Number(cfg.contador_mensal);
  const l = [{ id: "contas", nome: "Cobre as contas", valor: k > 0 ? r2(fixos / k) : 0 }];
  if (temSalario(cfg, mes)) l.push({ id: "salario", nome: "Cobre o pró-labore", valor: k > 0 ? r2((fixos + Number(cfg.salario_bruto)) / k) : 0 });
  l.push({ id: "meta", nome: "Meta", valor: r2(Number(cfg.meta_mensal)) });
  return l.filter((f) => f.valor > 0).sort((a, b) => a.valor - b.valor);
}

/** Lê um valor digitado em pt-BR: "1.500" é mil e quinhentos, "1.234,56" e "97,5" também valem. */
export function num(v) {
  let t = String(v ?? "").trim().replace(/^R\$\s*/, ""); if (!t) return 0;
  if (/,\d{1,2}$/.test(t)) t = t.replace(/\./g, "").replace(",", "."); else if (/^-?\d{1,3}(\.\d{3})+$/.test(t)) t = t.replace(/\./g, "");
  return /^-?\d+(\.\d+)?$/.test(t) ? Number(t) : NaN;
}

/** Saldo no fim de cada dia do mês, do saldo informado até a data pedida. */
export function saldoDiario(cfg, lancamentos, receitas, mes, ate) {
  const out = []; let d = [mes + "-01", cfg.caixa_desde].sort()[1];
  for (; mesDe(d) === mes && d <= ate; d = addDaysISO(d, 1)) out.push({ dia: d, n: +d.slice(8), total: caixa(cfg, lancamentos, receitas, d) });
  return out;
}

/** Para onde foi o dinheiro: total pago por categoria, do maior para o menor. */
export function gastosPorCategoria(lancamentos, mes) {
  const m = new Map();
  for (const l of lancamentos) if (l.status === "pago" && mesDe(l.pago_em) === mes) m.set(l.categoria, r2((m.get(l.categoria) || 0) + Number(l.valor)));
  return [...m].map(([categoria, total]) => ({ categoria, total })).sort((a, b) => b.total - a.total);
}

// ───── Extrato do banco (OFX ou CSV) ─────
export const TIPOS = { servico: "Serviço", produto: "Produto", afiliado: "Afiliado", adsense: "AdSense", tiktok_shop: "TikTok Shop", outro: "Outro" };
const REGRAS_SAIDA = [["das", /simples nacional|\bDAS\b|receita federal/], ["inss_irrf", /\bdarf\b|\binss\b/i], ["contador", /contabil|contador/i], ["anuncio", /facebook|\bmeta\b|google ads|tiktok ads/i],
  ["assinaturas", /fatura|anthropic|claude|openai|chatgpt|adobe|google|capcut|canva|magnific|freepik|artlist|elevenlabs|suno|supabase|assinatura/i]];
const REGRAS_ENTRADA = [["produto", /kiwify|hotmart|eduzz|monetizze/i], ["adsense", /adsense|google/i], ["tiktok_shop", /tiktok/i], ["afiliado", /afiliad|amazon|shopee|mercado livre/i], ["outro", /estorno|reembolso|rendimento/i]];
const INTERNA = /\brdb\b|caixinha|resgate|aplica[cç][aã]o/i;

function linhasCsv(texto) {
  const sep = (texto.split("\n")[0].match(/;/g) || []).length > (texto.split("\n")[0].match(/,/g) || []).length ? ";" : ",";
  const out = [[]]; let c = "", q = false;
  for (let i = 0; i < texto.length; i++) {
    const x = texto[i];
    if (q) { if (x === '"') { if (texto[i + 1] === '"') { c += '"'; i++; } else q = false; } else c += x; }
    else if (x === '"') q = true;
    else if (x === sep) { out.at(-1).push(c); c = ""; }
    else if (x === "\n") { out.at(-1).push(c); c = ""; out.push([]); }
    else if (x !== "\r") c += x;
  }
  out.at(-1).push(c); return out.filter((l) => l.some((v) => v.trim()));
}
const dataBr = (v) => { const m = String(v).trim().match(/^(\d{2})\/(\d{2})\/(\d{4})/); return m ? `${m[3]}-${m[2]}-${m[1]}` : /^\d{4}-\d{2}-\d{2}/.test(v.trim()) ? v.trim().slice(0, 10) : null; };

/** Lê o arquivo exportado pelo banco. Devolve { itens: [{ id, dia, valor, descricao }], saldo, saldoEm }. Valor negativo é saída. */
export function lerExtrato(texto) {
  texto = String(texto).replace(/^\uFEFF/, ""); const brutos = []; let saldo = null, saldoEm = null;
  const dia8 = (v) => (/^\d{8}/.test(v || "") ? `${v.slice(0, 4)}-${v.slice(4, 6)}-${v.slice(6, 8)}` : null);
  if (/<OFX>/i.test(texto)) {
    const tag = (b, t) => b.match(new RegExp(`<${t}>([^<\\r\\n]*)`, "i"))?.[1].trim();
    const limpa = (v) => (v || "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
    for (const b of texto.split(/<STMTTRN>/i).slice(1)) { const t = b.split(/<\/STMTTRN>|<\/BANKTRANLIST>/i)[0]; brutos.push({ id: tag(t, "FITID"), dia: dia8(tag(t, "DTPOSTED")), valor: num(tag(t, "TRNAMT")), descricao: limpa(tag(t, "MEMO") || tag(t, "NAME")) }); }
    const l = texto.match(/<LEDGERBAL>[\s\S]*/i)?.[0]; if (l && tag(l, "BALAMT")) { saldo = num(tag(l, "BALAMT")); saldoEm = dia8(tag(l, "DTASOF")); if (Number.isNaN(saldo)) saldo = null; }
  } else {
    const [cab, ...ls] = linhasCsv(texto), acha = (re) => (cab || []).findIndex((c) => re.test(c.trim()));
    const iD = acha(/^data/i), iV = acha(/^valor/i), iI = acha(/^identificador|^id$/i), iT = acha(/^descri|^hist|^t[ií]tulo/i);
    if (iD < 0 || iV < 0 || iT < 0) throw new Error("Arquivo não reconhecido. Use o extrato em OFX ou CSV exportado pelo banco.");
    for (const l of ls) brutos.push({ id: iI >= 0 ? l[iI]?.trim() : "", dia: dataBr(l[iD] || ""), valor: num(l[iV]), descricao: (l[iT] || "").trim() });
  }
  const vezes = new Map(); let ignoradas = 0;
  const itens = brutos.flatMap((b) => {
    if (!b.dia || !Number.isFinite(b.valor) || b.valor === 0) { ignoradas++; return []; }
    const descricao = (b.descricao || "Sem descrição").replace(/\s+/g, " ").slice(0, 200), base = b.id || `${b.dia}|${b.valor}|${descricao.slice(0, 50)}`, n = (vezes.get(base) || 0) + 1; vezes.set(base, n);
    return [{ id: (n > 1 ? `${base}#${n}` : base).slice(0, 120), dia: b.dia, valor: r2(b.valor), descricao }];
  }).sort((a, b) => (a.dia < b.dia ? 1 : a.dia > b.dia ? -1 : 0));
  if (!itens.length) throw new Error("Nenhuma movimentação encontrada nesse arquivo.");
  return { itens, saldo, saldoEm, ignoradas };
}

const distancia = (a, b) => Math.abs(new Date(a + "T00:00:00Z") - new Date(b + "T00:00:00Z")) / 864e5;
/** Compara o extrato com o que já está lançado. acao: repetida, interna, liga (já existe à mão ou é uma conta a pagar) ou nova. */
export function conciliar(itens, { receitas, lancamentos }) {
  const ids = new Set([...receitas, ...lancamentos].map((x) => x.banco_id).filter(Boolean)), usados = new Set();
  return itens.map((i) => {
    const entrada = i.valor > 0, valor = Math.abs(i.valor), regra = (entrada ? REGRAS_ENTRADA : REGRAS_SAIDA).find(([, re]) => re.test(i.descricao));
    const o = { ...i, entrada, valor, categoria: regra?.[0] || (entrada ? "servico" : "outro") };
    if (ids.has(i.id)) return { ...o, acao: "repetida" };
    if (INTERNA.test(i.descricao)) return { ...o, acao: "interna" };
    const igual = (x) => !x.archived_at && !x.banco_id && !usados.has(x.id) && Math.abs(Number(x.valor) - valor) < 0.005;
    const alvo = (entrada ? receitas.filter((r) => igual(r) && distancia(r.dia, i.dia) <= 3).map((x) => [x, distancia(x.dia, i.dia)])
      : lancamentos.filter((l) => igual(l) && (l.status === "pago" ? distancia(l.pago_em, i.dia) <= 3 : distancia(l.dia, i.dia) <= 10 && (l.categoria !== "pro_labore" || l.aprovado_em))).map((x) => [x, distancia(x.pago_em || x.dia, i.dia)]))
      .sort((a, b) => a[1] - b[1])[0]?.[0];
    if (alvo) { usados.add(alvo.id); return { ...o, acao: "liga", alvo }; }
    return { ...o, acao: "nova" };
  });
}

export async function rates() {
  try { const j = await (await fetch("https://open.er-api.com/v6/latest/BRL")).json(); return { ok: true, r: j.rates, when: j.time_last_update_utc }; }
  catch { return { ok: false, r: { BRL: 1 } }; }
}
