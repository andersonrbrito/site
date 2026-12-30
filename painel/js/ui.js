import { h, L, PRIO_COLOR, fmtDate, isOverdue, STATUSES } from "./util.js";

const P = {
  dashboard: "M3 18a9 9 0 0 1 18 0M12 18l5-6M6 18h0M18 18h0M5 13.5l1.5.8M12 9v1.5",
  hoje: "M12 3v2M12 19v2M5 12H3M21 12h-2M6.3 6.3 7.8 7.8M16.2 16.2l1.5 1.5M6.3 17.7l1.5-1.5M16.2 7.8l1.5-1.5M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z",
  tarefas: "M9 6h12M9 12h12M9 18h12M3 6l1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17",
  projetos: "M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z",
  inbox: "M3 13l3-8h12l3 8v6H3zM3 13h5l1 3h6l1-3h5",
  agenda: "M4 6h16v14H4zM4 10h16M8 3v4M16 3v4",
  historico: "M12 7v5l3 2M4 12a8 8 0 1 0 2.5-5.8M4 4v4h4",
  config: "M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M14 4v4M8 10v4M16 16v4",
  busca: "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-4.5-4.5",
  postador: "M4 20l4-1L19 8a2.1 2.1 0 0 0-3-3L5 16zM14 7l3 3M4 20h16",
  portfolios: "M3 7h18v13H3zM8 7V4h8v3M3 12h18",
  trampos: "M4 8h16v11H4zM9 8V5h6v3M4 13h16",
  kitbf: "M4 9h16v11H4zM4 9l8-5 8 5M12 9v11M8 13h.01M16 13h.01",
  youtube: "M3 7a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3zM10 9l5 3-5 3z",
  social: "M4 4h16v12H8l-4 4zM8 9h8M8 12h5",
  prompts: "M4 6h16M4 12h10M4 18h7M17 14l3 3-3 3",
  skills: "M12 3l2.5 5 5.5.8-4 3.9.9 5.5L12 15.6 7.1 18.2 8 12.7 4 8.8l5.5-.8z",
  setup: "M3 5h18v11H3zM8 20h8M12 16v4",
  financeiro: "M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6",
  contabilidade: "M5 3h14v18l-2.3-1.5L14.3 21 12 19.5 9.7 21l-2.4-1.5L5 21zM9 8h6M9 12h6M9 16h3",
  desempenho: "M4 19h16M6 15l4-5 4 3 5-7",
  influencers: "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 20a8 8 0 0 1 16 0",
  afiliacoes: "M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1",
  carrosseis: "M3 8l9-5 9 5zM12 3V1.5M6 8v10M12 8v10M18 8v10M4.5 13.5h3M10.5 11.5h3M16.5 14.5h3M3 18h18M4 21h16",
  mapa: "M12 12m-2.5 0a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0M5 5m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M19 5m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M5 19m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M19 19m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M6.5 6.5l3.7 3.7M17.5 6.5l-3.7 3.7M6.5 17.5l3.7-3.7M17.5 17.5l-3.7-3.7",
  office: "M3 21V7l9-4 9 4v14M7 21v-5h4v5M14 11h3M14 15h3M7 11h3",
  agentes: "M9 3h6M12 3v3M6 6h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2zM9 12h0M15 12h0M9 16h6M2 11v3M22 11v3",
  perfis: "M8 7a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM2 20a6 6 0 0 1 12 0M16 6a3 3 0 1 1 0 6M18 14a5 5 0 0 1 4 6",
  notas: "M5 3h14v12l-6 6H5zM13 21v-6h6M8 8h8M8 12h5",
  aprovacoes: "M9 12l2 2 4-4M4 4h16v16H4z",
  produtos: "M6 2h9l5 5v15H6zM14 2v6h6M9 13h8M9 17h5",
  estudio: "M3 6h18v12H3zM10 9l5 3-5 3zM7 3l2 3M15 3l2 3",
  emails: "M3 6h18v12H3zM3 7l9 6 9-6",
  miner: "M14 4l6 6M17 7L7 17M5 15l4 4M3 21l3-3M12 3l9 9",
};
export function icon(name, size = 16) {
  const s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  s.setAttribute("width", size); s.setAttribute("height", size); s.setAttribute("viewBox", "0 0 24 24");
  s.setAttribute("fill", "none"); s.setAttribute("stroke", "currentColor"); s.setAttribute("stroke-width", "1.7");
  s.setAttribute("stroke-linecap", "round"); s.setAttribute("stroke-linejoin", "round"); s.setAttribute("aria-hidden", "true");
  const p = document.createElementNS("http://www.w3.org/2000/svg", "path"); p.setAttribute("d", P[name] || P.dashboard); s.append(p);
  return s;
}

export const toast = (text, opts = {}) => window.dispatchEvent(new CustomEvent("aos:toast", { detail: { text, ...opts } }));

// Copiar texto de forma confiável (iPhone incluso). Chame DENTRO do toque/clique, antes de qualquer await:
// o Safari só deixa copiar enquanto o gesto do usuário está "ativo". Usa os dois caminhos (execCommand síncrono
// e Clipboard API); se o navegador recusar os dois, abre uma janela com o texto já selecionado para copiar na mão.
export function copiarTexto(texto, msg = "Copiado.") {
  const t = String(texto ?? "");
  // 1º a Clipboard API, chamada na hora do toque (no iPhone é o caminho que funciona; o execCommand com
  // campo escondido abria teclado e atrasava). O execCommand fica só de reserva.
  const api = navigator.clipboard?.writeText ? navigator.clipboard.writeText(t).then(() => true, () => false) : Promise.resolve(false);
  return api.then((a) => {
    if (a || copiaExec(t)) { toast(`${msg.replace(/\.$/, "")} (${t.length} caracteres).`); return true; }
    copiaManual(t); return false;
  });
}

// Compartilhar texto pela folha do sistema (iPhone: Copiar, AirDrop, Instagram; Mac Safari: AirDrop).
export const PODE_COMPARTILHAR_TEXTO = typeof navigator !== "undefined" && !!navigator.share;
export async function compartilharTexto(texto, titulo = "") {
  const t = String(texto ?? "");
  if (!navigator.share) return copiarTexto(t, "Legenda copiada.");
  // No Mac o AirDrop não aparece para texto puro: lá a legenda vai como arquivo .txt (no iPhone abre direto no Notas/Arquivos).
  const mac = typeof matchMedia === "function" && !matchMedia("(pointer: coarse)").matches;
  const arq = mac && typeof File === "function" ? [new File([t], "legenda.txt", { type: "text/plain" })] : null;
  const dados = arq && navigator.canShare?.({ files: arq }) ? { files: arq } : titulo ? { text: t, title: titulo } : { text: t };
  if (dados.files) copiarTexto(t, "Legenda copiada. No iPhone também dá pra colar direto (área de transferência universal).");
  try { await navigator.share(dados); return true; }
  catch (e) { if (e.name !== "AbortError") return copiarTexto(t, "Legenda copiada."); return false; }
}

function copiaExec(t) {
  let ok = false;
  try {
    const ta = document.createElement("textarea");
    ta.value = t; ta.readOnly = true; ta.setAttribute("aria-hidden", "true");
    Object.assign(ta.style, { position: "fixed", top: "0", left: "0", width: "1px", height: "1px", opacity: "0", fontSize: "16px", border: "0", padding: "0" });
    document.body.append(ta);
    ta.select(); ta.setSelectionRange(0, t.length);
    ok = document.execCommand("copy");
    ta.remove();
  } catch { ok = false; }
  return ok;
}

function copiaManual(t) {
  const area = h("textarea", { class: "textarea copy-dlg-txt", readonly: true, rows: 10 });
  area.value = t;
  const fechar = () => { dlg.close(); dlg.remove(); };
  const dlg = h("dialog", { class: "copy-dlg" },
    h("b", null, "O navegador bloqueou a cópia automática"),
    h("p", { class: "muted small" }, "O texto já está selecionado: no iPhone, toque e segure em cima dele e escolha Copiar. No computador, Cmd+C."),
    area,
    h("div", { class: "flex", style: { justifyContent: "flex-end" } }, h("button", { class: "btn btn-sm", type: "button", onclick: fechar }, "Fechar")));
  dlg.addEventListener("close", () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
  area.focus(); area.select(); area.setSelectionRange(0, t.length);
}

export const pageHead = (title, eyebrow, ...actions) =>
  h("div", { class: "page-head" },
    h("div", null, h("div", { class: "mono eyebrow" }, "// ", eyebrow || title), h("h1", null, title)),
    h("div", { class: "flex" }, ...actions));

export const panel = (title, { count, color = "var(--accent)" } = {}, ...body) =>
  h("section", { class: "panel" },
    h("div", { class: "panel-head" }, h("span", { class: "pd", style: { background: color } }), h("h2", { class: "mono grow" }, title), count !== undefined && h("span", { class: "mono" }, count)),
    h("div", { class: "panel-body" }, ...body));

export const empty = (t) => h("p", { class: "empty" }, t);
export const alertBox = (t) => h("p", { class: "alert", role: "alert" }, t);
export const list = (items) => h("ul", { class: "stack", style: { listStyle: "none" } }, ...items);

export function taskRow(t, today, lead) {
  const late = isOverdue(t.due_date, t.status, today);
  return h("li", { class: `row${t.status === "concluido" ? " done" : ""}`, style: { "--bar-c": PRIO_COLOR[t.priority] } },
    lead,
    h("a", { href: `#/tarefas/${t.id}`, class: "grow" },
      h("div", { class: "title truncate" }, t.title),
      h("div", { class: "meta" },
        h("span", { class: "mono" }, `T-${t.seq}`),
        t.projects?.name && h("span", { class: "chip" }, t.projects.name),
        (t.priority === "urgente" || t.priority === "alta") && h("span", { class: `chip ${t.priority === "urgente" ? "danger" : "warn"}` }, L.priority[t.priority]),
        t.due_date && h("span", { class: `chip${late ? " danger" : ""}` }, (late ? "atrasada · " : "") + fmtDate(t.due_date)),
        t.status === "aguardando" && h("span", { class: "chip accent" }, "aguardando" + (t.waiting_for ? `: ${t.waiting_for}` : "")))));
}

/** Botão de concluir com atualização otimista e "Desfazer". */
export function completeButton(t, setStatus, onChange) {
  let done = t.status === "concluido", ver = t.version, busy = false;
  const btn = h("button", { class: "check", type: "button", "aria-pressed": String(done), "aria-label": done ? "Reabrir tarefa" : "Concluir tarefa" });
  const paint = () => { btn.setAttribute("aria-pressed", String(done)); btn.textContent = done ? "✓" : ""; btn.setAttribute("aria-label", done ? "Reabrir tarefa" : "Concluir tarefa"); };
  const change = async (to, v) => {
    if (busy) return; busy = true; done = to; paint();
    const r = await setStatus(t.id, v, to ? "concluido" : "a_fazer");
    busy = false;
    if (!r.ok) { done = !to; paint(); toast(r.error, { kind: "err" }); return; }
    ver = r.version; onChange?.();
    if (to) toast("Tarefa concluída.", { actionLabel: "Desfazer", onAction: () => change(false, ver) });
  };
  btn.addEventListener("click", () => change(!done, ver)); paint();
  return btn;
}

export function statusSelect(t, setStatus, onChange) {
  let ver = t.version, cur = t.status;
  const sel = h("select", { class: "select select-sm", "aria-label": "Mudar status" }, ...STATUSES.map((s) => h("option", { value: s, selected: s === cur }, L.status[s])));
  sel.addEventListener("change", async () => {
    const to = sel.value, prev = cur; cur = to; sel.disabled = true;
    const r = await setStatus(t.id, ver, to); sel.disabled = false;
    if (!r.ok) { cur = prev; sel.value = prev; toast(r.error, { kind: "err" }); return; }
    ver = r.version; onChange?.();
  });
  return sel;
}

/** Formulário que NÃO limpa os campos quando o salvamento falha. */
export function form(onSubmit, { reset = true, okText = "Salvo." } = {}, ...kids) {
  const msg = h("div", { class: "small", "aria-live": "polite", style: { minHeight: "20px" } });
  const f = h("form", { class: "grid-form", novalidate: true }, ...kids, msg);
  f.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = new FormData(f); // ler ANTES de desabilitar (campos desabilitados não entram no FormData)
    const btns = f.querySelectorAll("button, input, select, textarea");
    btns.forEach((b) => (b.disabled = true)); msg.textContent = "Salvando…"; msg.style.color = "var(--tx-3)";
    let r;
    try { r = await onSubmit(data); } catch { r = { ok: false, error: "Falha de conexão. Seus dados foram mantidos; tente de novo." }; }
    btns.forEach((b) => (b.disabled = false));
    if (r.ok) { msg.textContent = r.message || okText; msg.style.color = "var(--ok)"; if (reset) f.reset(); } else { msg.textContent = r.error; msg.style.color = "var(--danger)"; }
  });
  return f;
}

export const field = (label, control) => h("label", { class: "field" }, label, control);
export const input = (name, o = {}) => h("input", { class: "input", name, ...o });
export const select = (name, opts, cur, o = {}) => h("select", { class: "select", name, ...o }, ...opts.map(([v, t]) => h("option", { value: v, selected: v === cur }, t)));
export const textarea = (name, v, rows = 3) => { const t = h("textarea", { class: "textarea", name, rows }); t.value = v || ""; return t; };

// Painel que pode ser ocultado (para gravar a tela sem vazar informação). Lembra a escolha neste navegador.
export function hideable(key, panel) {
  const k = "aos_hide_" + key;
  let hidden = false; try { hidden = localStorage.getItem(k) === "1"; } catch {}
  const head = panel.querySelector(".panel-head"), body = panel.querySelector(".panel-body");
  const btn = document.createElement("button");
  btn.type = "button"; btn.className = "btn btn-ghost btn-sm hidebtn";
  const apply = () => { body.classList.toggle("is-hidden", hidden); btn.textContent = hidden ? "Mostrar" : "Ocultar"; };
  btn.onclick = () => { hidden = !hidden; try { localStorage.setItem(k, hidden ? "1" : "0"); } catch {} apply(); };
  head?.append(btn); apply();
  return panel;
}
