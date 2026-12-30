#!/usr/bin/env node
/* Agente de contabilidade: lê e grava no banco pelo tools/agente.py e calcula com painel/js/contabil.js (o mesmo da tela).
   Nunca move dinheiro. Não muda salário, meta nem alíquota (isso é só pela tela).
   node tools/contabilidade.mjs resumo [AAAA-MM]          situação do mês, contas em aberto e avisos
   node tools/contabilidade.mjs lancar [AAAA-MM]          lança as contas fixas do mês (não duplica)
   node tools/contabilidade.mjs fechar AAAA-MM            grava o fechamento de um mês já terminado
   node tools/contabilidade.mjs entrada '{"dia","valor","descricao","tipo"}'
   node tools/contabilidade.mjs gasto   '{"dia","valor","descricao","categoria"}'
   node tools/contabilidade.mjs pagar <id> <AAAA-MM-DD> [valor]     só quando o Anderson disser que pagou
   node tools/contabilidade.mjs extrato <arquivo.ofx|csv> [--gravar]   mostra o que entraria; só grava com --gravar */
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

process.removeAllListeners("warning"); // o painel não usa package.json com "type": o Node avisa à toa
const C = await import("../painel/js/contabil.js"), { todayISO, addDaysISO } = await import("../painel/js/util.js");

const PY = process.env.AGENTE_PY || join(dirname(fileURLToPath(import.meta.url)), "agente.py");
const brl = (v) => Number(v).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
const d = (iso) => iso.split("-").reverse().join("/");
const falha = (m) => { console.error("ERRO: " + m); process.exit(1); };
function db(op, tabela, arg) {
  let r; try { r = JSON.parse(execFileSync("python3", [PY, op, tabela, JSON.stringify(arg)], { encoding: "utf8", maxBuffer: 64e6, env: { ...process.env, PYTHONUTF8: "1" } })); } catch (e) { falha(e.message.split("\n")[0]); }
  if (r.error) falha(`${tabela}: ${r.error}`);
  return r.data ?? r;
}
const [cmd = "resumo", a1, a2, a3] = process.argv.slice(2), hoje = todayISO(), atual = C.mesDe(hoje);
const okMes = (m) => (/^\d{4}-(0[1-9]|1[0-2])$/.test(m) ? m : falha("mês inválido, use AAAA-MM"));
const okDia = (x) => (/^\d{4}-\d{2}-\d{2}$/.test(x || "") ? x : falha("data inválida, use AAAA-MM-DD"));

async function carregar(mes) {
  const cfg = db("select", "empresa_config", { eq: { slug: "empresa" }, is_null: ["archived_at"] })[0];
  if (!cfg) falha("empresa sem configuração: preencha na ContabilidadE_ do painel");
  const de = [cfg.caixa_desde, C.somaMes(mes, -13) + "-01"].sort()[0];
  const receitas = db("select", "receitas", { is_null: ["archived_at"], gte: { dia: de }, order: "dia", limit: 1000 });
  const todos = db("select", "lancamentos", { gte: { dia: de }, order: "dia", asc: true, limit: 1000 });
  if (receitas.length === 1000 || todos.length === 1000) falha("passou de 1.000 linhas: atualize o saldo inicial e a data dele na configuração");
  const subs = db("select", "subscriptions", { is_null: ["archived_at"], limit: 1000 }), fx = await C.rates();
  return { cfg, receitas, todos, lancamentos: todos.filter((l) => !l.archived_at), subs, fx };
}
const faltando = (mes, x) => { const tem = new Set(x.todos.map((l) => l.chave)); return C.contasDoMes(mes, { ...x, fx: x.fx.r, mesAtual: atual }).filter((c) => !tem.has(c.chave)); };

if (cmd === "resumo") {
  const mes = okMes(a1 || atual), x = await carregar(mes), r = C.resumoMes(mes, x), f = C.fatorR(mes, x.lancamentos, x.receitas), falta = faltando(mes, x);
  const abertas = x.lancamentos.filter((l) => l.status === "previsto" && (l.dia < hoje || C.mesDe(l.dia) === mes));
  console.log([`Mês ${mes}`, `Entrou ${brl(r.entrou)}${r.pct == null ? "" : `, ${Math.round(r.pct * 100)}% da meta (faltam ${brl(r.falta)})`}`, `Saiu ${brl(r.saiu)}, a pagar ${brl(r.aPagar)}`,
    `Caixa hoje ${brl(C.caixa(x.cfg, x.lancamentos, x.receitas, hoje))}`, `Fator R ${f.fator == null ? "sem entradas em 12 meses" : (f.fator * 100).toFixed(1).replace(".", ",") + "%"}`,
    ...abertas.map((l) => `${l.dia < hoje ? "ATRASADA" : l.dia <= addDaysISO(hoje, 5) ? "VENCE LOGO" : "a pagar"} · ${d(l.dia)} · ${l.descricao} · ${brl(l.valor)}${l.categoria === "pro_labore" && !l.aprovado_em ? " · SEM APROVAÇÃO (aprovar na tela)" : ""} · id ${l.id}`),
    ...falta.map((c) => `NÃO LANÇADA · ${d(c.dia)} · ${c.descricao} · ${brl(c.valor)}`), x.fx.ok ? "" : "Aviso: sem cotação do dólar agora."].filter(Boolean).join("\n"));
} else if (cmd === "lancar") {
  const mes = okMes(a1 || atual), x = await carregar(mes);
  let falta = faltando(mes, x);
  if (!x.fx.ok) falta = falta.filter((c) => c.categoria !== "assinaturas"); // sem câmbio o total sairia errado
  for (const c of falta) db("insert", "lancamentos", [c]); // uma por vez: as colunas mudam de conta para conta
  console.log(falta.length ? falta.map((c) => `Lançada: ${d(c.dia)} · ${c.descricao} · ${brl(c.valor)}`).join("\n") : "Nada novo para lançar.");
  if (!x.fx.ok) console.log("Assinaturas não lançadas: sem cotação do dólar agora. Rode de novo mais tarde.");
} else if (cmd === "fechar") {
  const mes = okMes(a1 || ""); if (mes >= atual) falha("só dá para fechar um mês que já terminou");
  const x = await carregar(mes), r = C.resumoMes(mes, x), fim = addDaysISO(C.somaMes(mes, 1) + "-01", -1), cx = C.caixa(x.cfg, x.lancamentos, x.receitas, fim);
  const cat = Object.entries(C.CATS).map(([k, n]) => [n, x.lancamentos.filter((l) => l.categoria === k && l.status === "pago" && C.mesDe(l.pago_em) === mes).reduce((s, l) => s + Number(l.valor), 0)]).filter(([, v]) => v > 0);
  const resumo = [`Entrou ${brl(r.entrou)} e saiu ${brl(r.saiu)}.`, `Resultado do mês: ${brl(r.resultado)}.`, r.pct == null ? "" : r.falta > 0 ? `Faltaram ${brl(r.falta)} para a meta.` : "Meta batida.", ...cat.map(([n, v]) => `${n}: ${brl(v)}`), r.aPagar > 0 ? `Ficou em aberto: ${brl(r.aPagar)}.` : "", `Caixa em ${d(fim)}: ${brl(cx)}.`].filter(Boolean).join("\n");
  db("upsert", "fechamentos", [{ mes, resumo, dados: { ...r, caixa: cx, categorias: Object.fromEntries(cat) } }]);
  console.log(resumo);
} else if (cmd === "entrada" || cmd === "gasto") {
  let o; try { o = JSON.parse(a1); } catch { falha("JSON inválido"); }
  if (!(Number(o.valor) > 0) || !o.descricao) falha("informe valor maior que zero e descrição");
  const base = { dia: okDia(o.dia), valor: Number(o.valor), descricao: String(o.descricao) };
  if (cmd === "entrada") db("insert", "receitas", [{ ...base, tipo: o.tipo || "servico" }]);
  else { if (!C.CATS[o.categoria || "outro"]) falha("categoria inválida: " + Object.keys(C.CATS).join(", ")); db("insert", "lancamentos", [{ ...base, categoria: o.categoria || "outro" }]); }
  console.log(`${cmd === "entrada" ? "Entrada registrada" : "Gasto lançado como a pagar"}: ${d(base.dia)} · ${base.descricao} · ${brl(base.valor)}`);
} else if (cmd === "pagar") {
  const l = db("select", "lancamentos", { eq: { id: a1 || "" }, is_null: ["archived_at"] })[0]; if (!l) falha("conta não encontrada");
  if (l.categoria === "pro_labore" && !l.aprovado_em) falha("o saque do pró-labore precisa ser aprovado pelo Anderson na tela");
  const valor = a3 === undefined ? Number(l.valor) : Number(a3); if (!(valor >= 0)) falha("valor inválido");
  db("update", "lancamentos", { id: l.id, version: l.version, rows: [{ status: "pago", pago_em: okDia(a2), valor }] });
  console.log(`Paga em ${d(a2)}: ${l.descricao} · ${brl(valor)}`);
} else if (cmd === "extrato") {
  let ext; try { const b = readFileSync(a1 || ""); let t; try { t = new TextDecoder("utf-8", { fatal: true }).decode(b); } catch { t = new TextDecoder("windows-1252").decode(b); } ext = C.lerExtrato(t); } catch (e) { falha(e.message); }
  const x = await carregar([C.mesDe(ext.itens.at(-1).dia), atual].sort()[0]), itens = C.conciliar(ext.itens, x), gravar = a2 === "--gravar", nomes = { ...C.TIPOS, ...C.CATS };
  if (ext.itens.some((i) => i.dia < x.cfg.caixa_desde)) console.log(`Aviso: há movimentações antes de ${d(x.cfg.caixa_desde)}, que já estão no saldo inicial.`);
  const pagar = (l, i) => db("update", "lancamentos", { id: l.id, version: l.version, rows: [{ banco_id: i.id, status: "pago", pago_em: i.dia, valor: i.valor }] });
  let n = 0;
  for (const i of itens) {
    const txt = `${d(i.dia)} · ${i.entrada ? "+" : "-"} ${brl(i.valor)} · ${i.descricao}`;
    if (i.acao === "repetida") continue;
    if (i.acao === "interna") { console.log(`PULADA (movimento interno do banco) · ${txt}`); continue; }
    if (i.acao === "liga" && i.entrada) { console.log(`JÁ LANÇADA como "${i.alvo.descricao}" · ${txt}`); continue; }
    console.log(`${i.acao === "liga" ? `BAIXA em "${i.alvo.descricao}"` : `NOVA (${nomes[i.categoria]})`} · ${txt}`); n++;
    if (!gravar) continue;
    if (i.acao === "liga") { if (i.alvo.status === "pago") db("update", "lancamentos", { id: i.alvo.id, version: i.alvo.version, rows: [{ banco_id: i.id }] }); else pagar(i.alvo, i); continue; }
    const base = { banco_id: i.id, dia: i.dia, valor: i.valor, descricao: i.descricao };
    if (i.entrada) { db("insert", "receitas", [{ ...base, tipo: i.categoria }]); continue; }
    db("insert", "lancamentos", [{ ...base, categoria: i.categoria }]); // o agente só cria conta em aberto; a baixa vem em seguida
    const l = db("select", "lancamentos", { eq: { banco_id: i.id } })[0]; if (l) pagar(l, i);
  }
  const rep = itens.filter((i) => i.acao === "repetida").length;
  console.log(`${gravar ? "Gravadas" : "Entrariam"}: ${n}. Já importadas antes: ${rep}.${ext.saldo == null ? "" : ` Saldo no banco: ${brl(ext.saldo)}.`}${gravar || !n ? "" : " Nada foi gravado: confira e rode de novo com --gravar."}`);
} else falha("comando desconhecido: resumo, lancar, fechar, entrada, gasto, pagar, extrato");
