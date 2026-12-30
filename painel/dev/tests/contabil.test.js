import { describe, it, expect } from "vitest";
import * as C from "../../js/contabil.js";

const cfg = { anexo: "III", aliquota_iii: "6", aliquota_v: "15.5", inss_pct: "11", inss_teto: "8475.55", salario_bruto: "10000", salario_dia: 10, salario_inicio: "2027-02-01", meta_mensal: "20000", contador_mensal: "100", fatura_dia: 5, caixa_inicial: "1000", caixa_desde: "2027-01-01" };
const subs = [{ card: "cinza", name: "A", amount: "120", currency: "BRL", period: "anual" }, { card: "cinza", name: "B", amount: "10", currency: "USD", period: "mensal" }, { card: "roxo", name: "C", amount: "99", currency: "BRL", period: "mensal" }, { card: "cinza", name: "D", amount: "7", currency: "BRL", period: "mensal", starts_on: "2027-06-01" }];
const fx = { BRL: 1, USD: 0.2 };

describe("pró-labore", () => {
  it("R$ 7.600: INSS 836 e IR 951,37", () => expect(C.proLabore(7600)).toEqual({ bruto: 7600, inss: 836, ir: 951.37, retido: 1787.37, liquido: 5812.63 }));
  it("isento de IR até 5.000 e INSS limitado ao teto", () => {
    expect(C.proLabore(5000)).toMatchObject({ inss: 550, ir: 0, liquido: 4450 });
    expect(C.proLabore(20000).inss).toBe(932.31);
    expect(C.proLabore(0).liquido).toBe(0);
  });
  it("a redução do IR é contínua nas bordas", () => {
    expect(C.proLabore(5000.01).ir).toBeLessThan(1);
    expect(Math.abs(C.proLabore(7350).ir - C.proLabore(7350.01).ir)).toBeLessThan(1);
  });
});

describe("contas do mês", () => {
  const ctx = (o = {}) => ({ cfg, subs, receitas: [], fx, mesAtual: "2027-02", ...o });
  const por = (l) => Object.fromEntries(l.map((x) => [x.categoria, x]));
  it("antes do início não há pró-labore; no primeiro mês não há INSS", () => {
    expect(por(C.contasDoMes("2027-01", ctx({ mesAtual: "2027-01" }))).pro_labore).toBeUndefined();
    const fev = por(C.contasDoMes("2027-02", ctx()));
    expect(fev.pro_labore).toMatchObject({ dia: "2027-02-10", valor_bruto: 10000, chave: "pro-labore-2027-02" });
    expect(fev.inss_irrf).toBeUndefined(); expect(fev.das).toBeUndefined();
  });
  it("DAS e INSS são do mês anterior; fim de semana empurra o DAS e antecipa o DARF", () => {
    const mar = por(C.contasDoMes("2027-03", ctx({ mesAtual: "2027-03", receitas: [{ dia: "2027-02-15", valor: "15000" }] })));
    expect(mar.das).toMatchObject({ dia: "2027-03-22", valor: 900 }); // 20/03/2027 é sábado
    expect(mar.inss_irrf.dia).toBe("2027-03-19");
  });
  it("mês anterior aberto estima pela meta", () => expect(por(C.contasDoMes("2027-03", ctx())).das).toMatchObject({ valor: 1200, nota: "6% sobre a meta (Anexo III)" }));
  it("assinaturas: só empresa, média mensal, câmbio, início futuro e sem cotação", () => {
    expect(C.assinaturasDoMes(subs, "2027-02", fx)).toEqual({ total: 60, semCotacao: [], qtd: 2 });
    expect(C.assinaturasDoMes(subs, "2027-06", fx).total).toBe(67);
    expect(C.assinaturasDoMes(subs, "2027-02")).toEqual({ total: 10, semCotacao: ["B"], qtd: 2 });
  });
});

describe("caixa, resultado e Fator R", () => {
  const receitas = [{ dia: "2026-12-31", valor: "999" }, { dia: "2027-02-01", valor: "5000.10" }];
  const lancamentos = [{ categoria: "pro_labore", status: "pago", dia: "2027-02-10", pago_em: "2027-02-10", valor: "1000.05", valor_bruto: "1400" }, { categoria: "das", status: "previsto", dia: "2027-02-22", pago_em: null, valor: "300" }];
  it("caixa ignora o que é anterior ao saldo informado e o que não foi pago", () => {
    expect(C.caixa(cfg, lancamentos, receitas, "2027-02-28")).toBe(5000.05);
    expect(C.caixa(cfg, lancamentos, receitas, "2027-01-31")).toBe(1000);
  });
  it("resumo separa pago de previsto", () => expect(C.resumoMes("2027-02", { cfg, lancamentos, receitas })).toMatchObject({ entrou: 5000.1, saiu: 1000.05, aPagar: 300, resultado: 4000.05, sobraPrevista: 3700.05 }));
  it("Fator R usa os 12 meses anteriores e o bruto", () => {
    expect(C.fatorR("2027-02", lancamentos, receitas)).toEqual({ folha: 0, receita: 999, fator: 0 });
    expect(C.fatorR("2027-03", lancamentos, receitas).folha).toBe(1400);
    expect(C.fatorR("2027-03", [], []).fator).toBeNull();
  });
  it("mês padrão fecha a conta nos dois anexos", () => {
    expect(C.mesPadrao(cfg, 60)).toMatchObject({ imposto: 1200, sobra: 8640 });
    expect(C.mesPadrao(cfg, 60, "V")).toMatchObject({ imposto: 3100, sobra: 6740 });
  });
});

describe("fases", () => {
  it("cada fase já inclui o DAS: faturando o valor dela, as contas fecham em zero", () => {
    const f = C.fases("2027-02", cfg, 60);
    expect(f.map((x) => x.id)).toEqual(["contas", "salario", "meta"]);
    expect(Math.abs(C.mesPadrao(cfg, 60, "III", f[1].valor).sobra)).toBeLessThan(0.02);
  });
  it("sem pró-labore ou sem meta a fase some; meta abaixo do salário vem antes", () => {
    expect(C.fases("2027-01", cfg, 60).map((x) => x.id)).toEqual(["contas", "meta"]);
    expect(C.fases("2027-02", { ...cfg, meta_mensal: 0 }, 60).map((x) => x.id)).toEqual(["contas", "salario"]);
    expect(C.fases("2027-02", { ...cfg, meta_mensal: 5000 }, 60).map((x) => x.id)).toEqual(["contas", "meta", "salario"]);
  });
  it("INSS e IR seguem o saque aprovado do mês anterior", () => {
    const l = [{ chave: "pro-labore-2027-02", valor_bruto: "5000", aprovado_em: "2027-02-10T12:00:00Z" }];
    const inss = (lancamentos) => C.contasDoMes("2027-03", { cfg, subs, fx, mesAtual: "2027-03", lancamentos }).find((x) => x.categoria === "inss_irrf").valor;
    expect(inss(l)).toBe(550); expect(inss([{ ...l[0], aprovado_em: null }])).toBe(C.proLabore(10000).retido);
  });
});

describe("valor digitado", () => it("ponto de milhar, vírgula e R$", () => {
  expect(["1.500", "1.234,56", "97,5", "97.50", "R$ 2.000,00", "", "-10.00"].map(C.num)).toEqual([1500, 1234.56, 97.5, 97.5, 2000, 0, -10]);
  expect(C.num("abc")).toBeNaN(); expect(C.num("1,2,3")).toBeNaN();
}));

describe("extrato do banco", () => {
  const csv = 'Data,Valor,Identificador,Descrição\n01/02/2027,1500.00,a1,"Transferência recebida, Cliente X"\n05/02/2027,-120.50,a2,Pagamento de fatura\n06/02/2027,-500.00,a3,Aplicação RDB\n';
  const ofx = "OFXHEADER:100\n<OFX><BANKTRANLIST><STMTTRN><TRNTYPE>CREDIT</TRNTYPE><DTPOSTED>20270201000000[-3:BRT]</DTPOSTED><TRNAMT>1500.00</TRNAMT><FITID>a1</FITID><MEMO>Cliente X &amp; Cia</MEMO></STMTTRN>\n<STMTTRN>\n<DTPOSTED>20270205\n<TRNAMT>-120.50\n<FITID>a2\n<MEMO>Pagamento de fatura\n</STMTTRN></BANKTRANLIST><LEDGERBAL><BALAMT>879.50</BALAMT><DTASOF>20270206</DTASOF></LEDGERBAL></OFX>";
  it("lê CSV com vírgula entre aspas", () => expect(C.lerExtrato(csv).itens.map((i) => [i.id, i.dia, i.valor, i.descricao])).toEqual([["a3", "2027-02-06", -500, "Aplicação RDB"], ["a2", "2027-02-05", -120.5, "Pagamento de fatura"], ["a1", "2027-02-01", 1500, "Transferência recebida, Cliente X"]]));
  it("lê OFX com e sem fechamento das tags, e o saldo", () => {
    const r = C.lerExtrato(ofx); expect(r).toMatchObject({ saldo: 879.5, saldoEm: "2027-02-06" });
    expect(r.itens).toEqual([{ id: "a2", dia: "2027-02-05", valor: -120.5, descricao: "Pagamento de fatura" }, { id: "a1", dia: "2027-02-01", valor: 1500, descricao: "Cliente X & Cia" }]);
  });
  it("sem identificador, duas linhas iguais ganham ids diferentes e estáveis", () => {
    const t = "Data;Valor;Descrição\n01/02/2027;-10,00;Café\n01/02/2027;-10,00;Café"; const a = C.lerExtrato(t).itens.map((i) => i.id);
    expect(new Set(a).size).toBe(2); expect(C.lerExtrato(t).itens.map((i) => i.id)).toEqual(a);
  });
  it("arquivo errado dá erro claro", () => expect(() => C.lerExtrato("a,b\n1,2")).toThrow(/não reconhecido/));
  it("concilia: repetida, interna, conta a pagar, lançada à mão e nova", () => {
    const itens = [{ id: "r", dia: "2027-02-01", valor: 10, descricao: "x" }, { id: "i", dia: "2027-02-01", valor: -500, descricao: "Aplicação RDB" }, { id: "c", dia: "2027-02-11", valor: -120.5, descricao: "Fatura" }, { id: "m", dia: "2027-02-02", valor: 1500, descricao: "Pix" }, { id: "m2", dia: "2027-02-02", valor: 1500, descricao: "Pix" }, { id: "p", dia: "2027-02-10", valor: -6000, descricao: "Transferência enviada" }];
    const r = C.conciliar(itens, { receitas: [{ id: 1, dia: "2027-02-01", valor: "10", banco_id: "r" }, { id: 2, dia: "2027-02-01", valor: "1500.00" }], lancamentos: [{ id: 3, dia: "2027-02-05", valor: "120.50", status: "previsto", categoria: "assinaturas" }, { id: 4, dia: "2027-02-10", valor: "6000", status: "previsto", categoria: "pro_labore", aprovado_em: null }] });
    expect(r.map((x) => [x.acao, x.alvo?.id])).toEqual([["repetida", undefined], ["interna", undefined], ["liga", 3], ["liga", 2], ["nova", undefined], ["nova", undefined]]);
  });
  it("saldo diário começa no saldo informado e gastos saem por categoria", () => {
    const lan = [{ status: "pago", categoria: "das", pago_em: "2027-02-02", valor: "100" }, { status: "previsto", categoria: "das", dia: "2027-02-03", valor: "9" }];
    expect(C.saldoDiario({ caixa_inicial: 1000, caixa_desde: "2027-02-01" }, lan, [], "2027-02", "2027-02-03").map((d) => d.total)).toEqual([1000, 900, 900]);
    expect(C.gastosPorCategoria(lan, "2027-02")).toEqual([{ categoria: "das", total: 100 }]);
  });
});

describe("assinaturas: data real da cobrança", () => {
  const s = (o) => ({ card: "cinza", name: "x", amount: 120, currency: "BRL", period: "mensal", billing_day: 30, ...o });
  it("plano anual cobra inteiro só no mês dele", () => {
    const l = [s({}), s({ period: "anual", billing_month: 12, amount: 1200 })];
    expect(C.cobrancasDoMes(l, "2026-12").total).toBe(1320); expect(C.cobrancasDoMes(l, "2027-01").total).toBe(120);
  });
  it("dia 30 em fevereiro vira o último dia e a próxima cobrança vira o ano", () => {
    expect(C.cobraEm(s({}), "2027-02")).toBe("2027-02-28");
    expect(C.proximaCobranca(s({ billing_day: 5 }), "2026-12-30")).toBe("2027-01-05");
    expect(C.proximaCobranca(s({}), "2026-12-30")).toBe("2026-12-30");
    expect(C.proximaCobranca(s({ billing_day: null }), "2026-12-30")).toBe(null);
  });
  it("converte moeda e avisa quando falta cotação", () => {
    expect(C.emReal(s({ currency: "TRY", amount: 100 }), { TRY: 10 })).toBe(10);
    expect(C.cobrancasDoMes([s({ currency: "TRY" })], "2027-01", { BRL: 1 }).semCotacao).toEqual(["x"]);
  });
});
