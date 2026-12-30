// AcervO_: tudo o que existe para criar vídeo (estilos, legendas, sons, packs, skills, referências) com exemplo visual.
// Dados: acervo/publico.json (no site) + privado.json (só no Mac, pelo espelho) + tabela acervo_itens (o que ele adiciona).
// Os dois JSON saem de tools/acervo_sync.py. Seleção e favoritos ficam neste navegador.
import { h } from "../util.js";
import { alertBox, toast, copiarTexto } from "../ui.js?v=20261117a";

const PUB = new URL("../../acervo/", import.meta.url).href;
const DV = "20261228c", TAB = "acervo_itens", LOTE = 48;
const PERFIS = ["@andersonbrito.mp4", "@ander.sbrito", "@andrstudios", "Fato Indigesto", "Kairos", "Mazzaropi", "Índia Narah", "Transe Visual", "Cliente"];
const FORMATOS = ["Reel 9:16", "Carrossel 4:5", "Story", "Vídeo 16:9", "Anúncio"];
const guarda = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
const le = (k, pad) => { try { return JSON.parse(localStorage.getItem(k)) ?? pad; } catch { return pad; } };
const plano = (s) => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const seguro = (u) => (/^https?:\/\//i.test(u || "") ? u : "");
const TOQUE = typeof matchMedia === "function" && matchMedia("(hover: none)").matches;
const CALMO = typeof matchMedia === "function" && matchMedia("(prefers-reduced-motion: reduce)").matches;

// Mesma regra da AprovaçõeS_: no Mac (porta 8090) lê do disco; fora dele, pelo túnel guardado em ap-mac.
function baseMac(query) {
  if (/^(localhost|127\.0\.0\.1)$/.test(location.hostname) && location.port === "8090") return "/_local/aprovacoes/acervo/";
  let m = ""; try { if (query.mac) localStorage.setItem("ap-mac", query.mac); m = (localStorage.getItem("ap-mac") || "").replace(/\/$/, ""); } catch {}
  return /^https:\/\/[a-z0-9-]+\.trycloudflare\.com$/.test(m) ? m + "/_local/aprovacoes/acervo/" : "";
}
let cache = null; // { pub, priv, mac } vale enquanto a aba do navegador estiver aberta
async function carregar(query) {
  const mac = baseMac(query);
  if (cache && cache.mac === mac && (cache.priv || !mac)) return cache;
  const lim = new AbortController(), t = setTimeout(() => lim.abort(), 6000);
  const [pub, priv] = await Promise.all([
    fetch(`${PUB}publico.json?v=${DV}`).then((r) => { if (!r.ok) throw new Error("catálogo não encontrado"); return r.json(); }),
    mac ? fetch(mac + "privado.json", { cache: "no-store", signal: lim.signal }).then((r) => (r.ok ? r.json() : null)).catch(() => null) : null,
  ]);
  clearTimeout(t);
  return (cache = { pub, priv, mac });
}

export default async function acervo(ctx) {
  const { sb, query } = ctx;
  const [{ pub, priv, mac }, meus] = await Promise.all([carregar(query), sb.from(TAB).select("*").is("archived_at", null).order("created_at", { ascending: false })]);
  const temTabela = !meus.error;
  const url = (f) => (!f ? "" : /^https:/.test(f) ? f : f.startsWith("mac:") ? (priv ? mac + f.slice(4) : "") : PUB + f);
  const doBanco = (r) => ({ id: "meu-" + r.id, c: r.categoria, n: r.nome, d: r.descricao || "", g: r.grupo || "Adicionados por mim", q: r.quando || "", u: r.pedido || "", p: r.caminho || "", l: seguro(r.link), img: /^data:image\/(webp|jpeg|png);base64,/.test(r.imagem || "") ? r.imagem : "", vid: seguro(r.video), meu: r });
  const base = [...pub.itens.map((x) => ({ ...x, img: url(x.i), vid: url(x.v), sons: x.s?.map((s) => ({ n: s.n, f: url(s.f) })) })),
    ...(priv?.itens || []).map((x) => ({ ...x, img: x.i ? mac + x.i : "", vid: x.v ? mac + x.v : "", sons: (x.s || []).map((s) => ({ n: s.n, f: mac + s.f })) }))];
  const itens = [...(meus.data || []).map(doBanco), ...base];
  const porId = new Map(itens.map((x) => [x.id, x]));
  const cats = pub.cats.map((c) => ({ ...c, l: itens.filter((x) => x.c === c.id || x.c2 === c.id) }));
  const nomeCat = (id) => cats.find((c) => c.id === id)?.n || id;
  itens.forEach((x) => { x.busca = plano([x.n, x.k, x.d, x.g, x.g2, x.q, x.st, nomeCat(x.c), x.c2 ? nomeCat(x.c2) : ""].join(" ")); });

  let sel = le("ac-sel", []).filter((id) => porId.has(id)), fav = le("ac-fav", []);
  let busca = "", cat = cats.some((c) => c.id === query.cat) || query.cat === "favoritos" ? query.cat : "", grupo = "", mostra = LOTE;
  const pagina = h("div", { class: "ac" }), corpo = h("div", { class: "ac-corpo" }), bandeja = h("div", { class: "ac-band", role: "region", "aria-label": "Itens escolhidos" });

  /* ---------- som: um por vez ---------- */
  const audio = new Audio(); let tocando = null;
  const parar = () => { audio.pause(); tocando?.classList.remove("on"); tocando = null; };
  audio.addEventListener("ended", parar);
  const botaoSom = (s) => { const b = h("button", { type: "button", class: "ac-som", title: s.n, onclick: (e) => { e.stopPropagation(); if (tocando === b) return parar(); parar(); audio.src = s.f; tocando = b; b.classList.add("on"); audio.play().catch(() => { parar(); toast("Não consegui tocar este som."); }); } }, h("i", { "aria-hidden": "true" }), h("span", { class: "truncate" }, s.n)); return b; };

  /* ---------- prévia ---------- */
  const obs = TOQUE && !CALMO && "IntersectionObserver" in window ? new IntersectionObserver((es) => es.forEach((e) => e.target._toca?.(e.isIntersecting)), { threshold: 0.85 }) : null;
  function previa(x) {
    const box = h("div", { class: "ac-prev" + (x.c2 && !x.sons && !/Estilos|Skills|Recortes/.test(x.g2) ? " alto" : "") });
    if (x.img) box.append(h("img", { src: x.img, alt: "", loading: "lazy", decoding: "async", onerror: (e) => { e.target.remove(); if (!box.querySelector(".ac-capa")) box.prepend(capa(x)); } }));
    else box.append(capa(x));
    if (x.vid && !x.meu) {
      let v = null;
      box._toca = (on) => {
        if (on && !v) { v = h("video", { src: x.vid, muted: true, loop: true, playsinline: true, "aria-hidden": "true" }); v.muted = true; v.addEventListener("playing", () => v?.classList.add("on")); box.append(v); v.play().catch(() => {}); }
        else if (!on && v) { v.pause(); v.removeAttribute("src"); v.load(); v.remove(); v = null; }
      };
      box.append(h("span", { class: "ac-mov", "aria-hidden": "true" }));
      obs?.observe(box);
    } else if (seguro(x.h)) { // animação ao vivo: a página do autor roda isolada, só enquanto o mouse está em cima
      let q = null, esp = 0;
      box._toca = (on) => {
        clearTimeout(esp);
        if (on && !q) esp = setTimeout(() => { q = quadro(x); q.addEventListener("load", () => q?.classList.add("on")); box.append(q); }, 250);
        else if (!on && q) { q.remove(); q = null; }
      };
      box.append(h("span", { class: "ac-mov", "aria-hidden": "true" }));
    }
    return box;
  }
  // Código de terceiros: sandbox sem allow-same-origin, então não enxerga o painel nem o login.
  const quadro = (x, som) => h("iframe", { class: "ac-ao-vivo", src: x.h + (som ? (x.h.includes("#") ? "&" : "#") + "sound=1" : ""), title: `Exemplo animado de ${x.n}`, sandbox: "allow-scripts", allow: "autoplay", referrerpolicy: "no-referrer", scrolling: "no", tabindex: som ? "0" : "-1" });
  const capa = (x) => (x.sons?.length ? h("div", { class: "ac-capa ac-onda" }, ...Array.from({ length: 28 }, (_, i) => h("i", { style: { height: `${18 + ((x.id.charCodeAt(i % x.id.length) * (i + 3)) % 70)}%` } })))
    : h("div", { class: "ac-capa" }, h("span", null, x.ex || x.u || x.d)));

  /* ---------- cartão ---------- */
  const alterna = (id) => { sel = sel.includes(id) ? sel.filter((i) => i !== id) : [...sel, id]; guarda("ac-sel", sel); marca(); };
  const marca = () => { pagina.querySelectorAll("[data-ac]").forEach((c) => { const on = sel.includes(c.dataset.ac); c.classList.toggle("sel", on); const b = c.querySelector(".ac-add"); if (b) { b.setAttribute("aria-pressed", on); b.textContent = on ? "✓" : "+"; b.title = on ? "Tirar da seleção" : "Selecionar"; } }); desenhaBandeja(); };
  function cartao(x, lista) {
    const p = previa(x), on = sel.includes(x.id);
    const c = h("article", { class: "ac-card" + (on ? " sel" : ""), dataset: { ac: x.id } },
      h("button", { type: "button", class: "ac-abre", onclick: () => detalhe(x, lista) }, p,
        h("span", { class: "ac-tx" }, h("b", null, x.n), h("small", null, x.d))),
      x.st && !["em uso", "instalado", "Premiere"].includes(x.st) ? h("span", { class: "ac-st" }, x.st) : null,
      h("button", { type: "button", class: "ac-add", "aria-label": `Selecionar ${x.n}`, "aria-pressed": on, title: on ? "Tirar da seleção" : "Selecionar", onclick: () => alterna(x.id) }, on ? "✓" : "+"),
      x.sons?.length ? h("div", { class: "ac-sons" }, ...x.sons.slice(0, 3).map(botaoSom)) : null);
    if (!TOQUE && !CALMO) { c.addEventListener("mouseenter", () => p._toca?.(true)); c.addEventListener("mouseleave", () => p._toca?.(false)); }
    return c;
  }

  /* ---------- janelas ---------- */
  function janela(classe, rotulo, aoFechar) {
    const d = h("dialog", { class: "ac-dlg " + classe, "aria-label": rotulo });
    const sai = () => d.close();
    d.addEventListener("click", (e) => { if (e.target === d && classe !== "ac-form") d.close(); });
    d.addEventListener("close", () => { window.removeEventListener("hashchange", sai); parar(); d.remove(); aoFechar?.(); });
    window.addEventListener("hashchange", sai); document.body.append(d);
    return d;
  }
  const fechaBt = (d) => h("button", { type: "button", class: "ac-x", "aria-label": "Fechar", onclick: () => d.close() }, "×");
  const pedidoDe = (x) => x.ex && x.c !== "motores" ? x.ex : x.u || `Use ${x.n}.`;

  function detalhe(x, lista) {
    const d = janela("ac-det", x.n); let i = lista.indexOf(x);
    const vai = (n) => { i = (i + n + lista.length) % lista.length; desenha(); };
    d.addEventListener("keydown", (e) => { if (e.target.matches("input,textarea,video")) return; if (e.key === "ArrowRight") vai(1); if (e.key === "ArrowLeft") vai(-1); });
    const desenha = () => {
      parar(); const x = lista[i], linha = (t, v) => (v ? h("div", { class: "ac-lin" }, h("span", null, t), h("p", null, v)) : null);
      const midia = x.vid ? h("video", { src: x.vid, poster: x.img || null, muted: true, loop: true, playsinline: true, controls: !!x.meu, autoplay: !CALMO }) : seguro(x.h) ? h("div", { class: "ac-palco", style: x.img ? { backgroundImage: `url("${x.img}")` } : {} }, quadro(x, true)) : x.img ? h("img", { src: x.img, alt: `Exemplo de ${x.n}` }) : capa(x);
      if (x.vid) midia.muted = true;
      // Nos packs a folha mostra todas as amostras: fica junto do clipe.
      const folha = x.vid && x.img && x.vr ? h("img", { class: "ac-folha", src: x.img, alt: "Amostras do pack" }) : null;
      const bSel = h("button", { type: "button", class: "btn", onclick: () => { alterna(x.id); desenha(); } }, sel.includes(x.id) ? "✓ Selecionado" : "Selecionar");
      const bFav = h("button", { type: "button", class: "btn btn-ghost", "aria-pressed": fav.includes(x.id), onclick: () => { fav = fav.includes(x.id) ? fav.filter((f) => f !== x.id) : [...fav, x.id]; guarda("ac-fav", fav); desenha(); } }, fav.includes(x.id) ? "★ Favorito" : "☆ Favoritar");
      d.replaceChildren(fechaBt(d), h("div", { class: "ac-dm" }, midia, folha),
        h("div", { class: "ac-di" },
          h("div", { class: "mono small muted" }, [...new Set([nomeCat(x.c), x.g, x.c2 && nomeCat(x.c2)])].filter(Boolean).join(" · ")),
          h("h2", null, x.n), x.k && x.k !== x.n ? h("div", { class: "mono small muted" }, x.k) : null, h("p", { class: "ac-dd" }, x.d),
          linha("Quando usar", x.q), linha("Situação", x.st === "Premiere" ? "Arquivos editáveis para o Premiere" : x.st),
          x.sons?.length ? h("div", { class: "ac-lin" }, h("span", null, "Ouvir"), h("div", { class: "ac-sons" }, ...x.sons.map(botaoSom))) : null,
          x.vr?.length ? linha("Amostras", x.vr.join(", ")) : null,
          h("div", { class: "ac-lin" }, h("span", null, x.ex ? "Exemplo de pedido" : "Como pedir"), h("div", { class: "ac-ped" }, h("p", null, pedidoDe(x)), h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => copiarTexto(pedidoDe(x), "Pedido copiado.") }, "Copiar"))),
          linha("O que você recebe", x.r), linha("Se não ficar bom, responda", x.cr),
          x.p ? h("div", { class: "ac-lin" }, h("span", null, "Onde está"), h("div", { class: "ac-ped" }, h("p", { class: "mono" }, x.p), h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => copiarTexto(x.p, "Caminho copiado.") }, "Copiar"))) : null,
          h("div", { class: "ac-acts" }, bSel, bFav, x.l ? h("a", { class: "btn btn-ghost", href: x.l, target: "_blank", rel: "noopener" }, "Abrir link ↗") : null,
            x.meu ? h("button", { type: "button", class: "btn btn-ghost", onclick: () => { d.close(); formulario(x.meu); } }, "Editar") : null),
          lista.length > 1 ? h("div", { class: "ac-nav" }, h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => vai(-1) }, "← Anterior"), h("span", { class: "mono small muted" }, `${i + 1} de ${lista.length}`), h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => vai(1) }, "Próximo →")) : null));
      d.scrollTop = 0;
    };
    desenha(); d.showModal();
  }

  /* ---------- pedido pronto para outra sessão ---------- */
  function textoPedido(b) {
    const its = sel.map((id) => porId.get(id)), novo = its.some((x) => /testar|instalar|avaliar|desligada/i.test(x.st || ""));
    return [`Quero criar: ${b.oque.trim() || "(diga aqui o que quer criar)"}`, b.perfil ? `Perfil: ${b.perfil}` : null, b.formato ? `Formato: ${b.formato}` : null, "",
      "Use estes itens do meu acervo:", ...its.map((x, i) => [`${i + 1}. ${x.n} (${nomeCat(x.c)}): ${x.d}`, x.u && `   Como usar: ${x.u}`, x.p && `   Onde está: ${x.p}`, x.l && `   Link: ${x.l}`, x.st && `   Situação: ${x.st}`].filter(Boolean).join("\n")), "",
      "Antes de começar:", "- Abra os arquivos indicados e me diga em poucas linhas como vai combinar os itens.",
      "- Legenda da fala só com o pack ~/.claude/base/legendas. Lettering só em palavra ou frase de destaque.",
      its.some((x) => x.c === "referencias") && "- Nas referências, use a técnica com roteiro e visual próprios.",
      novo && "- Os itens ainda não instalados precisam de conferência de licença e do meu OK antes de instalar.",
      "- Nada é publicado sem a minha aprovação."].filter((l) => l !== false && l != null).join("\n");
  }
  function montar() {
    const d = janela("ac-mont", "Montar pedido"), b = le("ac-ped", { oque: "", perfil: "", formato: "" });
    const saida = h("pre", { class: "ac-pre", tabindex: "0" }), lista = h("ul", { class: "ac-mini" });
    const att = () => { guarda("ac-ped", b); saida.textContent = textoPedido(b); };
    const pinta = () => { if (!sel.length) return d.close(); lista.replaceChildren(...sel.map((id) => { const x = porId.get(id); return h("li", null, x.img ? h("img", { src: x.img, alt: "" }) : h("i"), h("span", { class: "grow" }, h("b", null, x.n), h("small", null, nomeCat(x.c))), h("button", { type: "button", "aria-label": `Tirar ${x.n}`, onclick: () => { alterna(id); pinta(); } }, "×")); })); att(); };
    const escolhe = (rot, k, ops) => h("div", { class: "ac-lin" }, h("span", null, rot), h("div", { class: "ac-chips" }, ...ops.map((o) => { const c = h("button", { type: "button", class: "chip" + (b[k] === o ? " on" : ""), "aria-pressed": b[k] === o, onclick: () => { b[k] = b[k] === o ? "" : o; [...c.parentNode.children].forEach((e) => { const on = e.textContent === b[k]; e.classList.toggle("on", on); e.setAttribute("aria-pressed", on); }); att(); } }, o); return c; })));
    const txt = h("textarea", { class: "textarea", rows: "3", placeholder: "Ex.: reel de 20 s explicando como edito com IA, abrindo com um número grande", oninput: (e) => { b.oque = e.target.value; att(); } }); txt.value = b.oque;
    d.append(fechaBt(d), h("div", { class: "ac-m1" }, h("h2", null, "Montar pedido"), h("label", { class: "ac-lin" }, h("span", null, "O que você quer criar"), txt), escolhe("Perfil", "perfil", PERFIS), escolhe("Formato", "formato", FORMATOS), h("div", { class: "ac-lin" }, h("span", null, "Itens escolhidos"), lista)),
      h("div", { class: "ac-m2" }, h("div", { class: "ac-lin" }, h("span", null, "Texto que vai para a sessão"), saida), h("button", { type: "button", class: "btn", onclick: () => copiarTexto(textoPedido(b), "Pedido copiado. Cole na sessão") }, "Copiar pedido")));
    pinta(); if (sel.length) { d.showModal(); if (!TOQUE) txt.focus(); }
  }
  function desenhaBandeja() {
    bandeja.hidden = !sel.length; pagina.classList.toggle("com-band", !!sel.length); if (!sel.length) return;
    bandeja.replaceChildren(h("div", { class: "ac-thumbs" }, ...sel.slice(-5).map((id) => { const x = porId.get(id); return x.img ? h("img", { src: x.img, alt: x.n, title: x.n }) : h("i", { title: x.n }, x.n.slice(0, 2)); })),
      h("b", { class: "grow" }, sel.length === 1 ? "1 item" : `${sel.length} itens`),
      h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => { sel = []; guarda("ac-sel", sel); marca(); } }, "Limpar"), h("button", { type: "button", class: "btn btn-sm", onclick: montar }, "Montar pedido"));
  }

  /* ---------- adicionar e editar ---------- */
  async function reduz(arq) { // imagem vira miniatura leve e vai junto no registro (sem gastar Storage)
    const im = await createImageBitmap(arq), r = Math.min(1, 520 / Math.max(im.width, im.height)), c = h("canvas", { width: Math.round(im.width * r), height: Math.round(im.height * r) });
    c.getContext("2d").drawImage(im, 0, 0, c.width, c.height);
    for (const q of [0.8, 0.6, 0.4]) { const u = c.toDataURL("image/jpeg", q); if (u.length < 150000) return u; }
    throw new Error("imagem muito pesada");
  }
  function formulario(r) {
    const d = janela("ac-form", r ? "Editar item" : "Adicionar item"); let imagem = r?.imagem || "";
    const campo = (rot, k, op = {}) => { const { area, dica, ...a } = op, e = h(area ? "textarea" : "input", { class: area ? "textarea" : "input", name: k, rows: area ? "2" : null, placeholder: dica, ...a }); e.value = r?.[k] || ""; return h("label", { class: "ac-lin" + (op.largo ? " largo" : "") }, h("span", null, rot), e); };
    const ver = h("div", { class: "ac-fimg" });
    const pinta = () => ver.replaceChildren(imagem ? h("img", { src: imagem, alt: "Exemplo" }) : h("span", null, "Clique, arraste ou cole uma imagem"));
    const recebe = async (f) => { if (!f?.type?.startsWith("image/")) return toast("Escolha um arquivo de imagem. Para vídeo, use o campo de link."); try { imagem = await reduz(f); pinta(); } catch (e) { toast("Não consegui ler esta imagem: " + e.message); } };
    const arq = h("input", { type: "file", accept: "image/*", onchange: (e) => recebe(e.target.files[0]) });
    const solta = h("label", { class: "ac-solta", ondragover: (e) => e.preventDefault(), ondrop: (e) => { e.preventDefault(); recebe(e.dataTransfer.files[0]); } }, ver, arq);
    d.addEventListener("paste", (e) => { const f = [...(e.clipboardData?.files || [])][0]; if (f) { e.preventDefault(); recebe(f); } });
    const sc = h("select", { class: "input", name: "categoria" }, ...cats.map((c) => h("option", { value: c.id, selected: c.id === (r?.categoria || cat) }, c.n)));
    const erro = h("p", { class: "alert", role: "alert", hidden: true }), salvar = h("button", { class: "btn", type: "submit" }, r ? "Salvar" : "Adicionar");
    const grava = async (dados) => {
      salvar.disabled = true; erro.hidden = true;
      const res = r ? await sb.from(TAB).update(dados).eq("id", r.id).eq("version", r.version).select("*").maybeSingle() : await sb.from(TAB).insert(dados).select("*").maybeSingle();
      if (res.error || !res.data) { salvar.disabled = false; erro.hidden = false; erro.textContent = res.error ? "Não salvou: " + res.error.message : "Este item mudou em outro lugar. Recarregue a página e tente de novo."; return; }
      d.close(); toast(dados.archived_at ? "Item arquivado." : r ? "Item salvo." : "Item adicionado."); ctx.refresh();
    };
    const f = h("form", { onsubmit: (e) => { e.preventDefault(); const v = Object.fromEntries([...new FormData(f)].map(([k, t]) => [k, String(t).trim() || null])); for (const k of ["link", "video"]) if (v[k] && !seguro(v[k])) { erro.hidden = false; erro.textContent = "Os links precisam começar com https://"; return; } grava({ ...v, imagem: imagem || null }); } },
      campo("Nome", "nome", { required: true, maxlength: "120" }), h("label", { class: "ac-lin" }, h("span", null, "Categoria"), sc),
      campo("Descrição", "descricao", { area: true, largo: true, required: true, maxlength: "1000", dica: "O que é, em uma ou duas frases" }), h("div", { class: "ac-lin largo" }, h("span", null, "Exemplo visual"), solta),
      campo("Quando usar", "quando", { maxlength: "500", dica: "Ex.: abertura de reel" }), campo("Grupo", "grupo", { maxlength: "60", dica: "Opcional" }),
      campo("Como pedir", "pedido", { area: true, largo: true, maxlength: "2000", dica: "A frase que você manda para a sessão" }),
      campo("Link", "link", { type: "url", maxlength: "500", dica: "https://" }), campo("Vídeo de exemplo (link .mp4)", "video", { type: "url", maxlength: "500", dica: "https://" }), campo("Pasta ou arquivo no Mac", "caminho", { largo: true, maxlength: "500" }),
      erro, h("div", { class: "ac-acts largo" }, salvar, r ? h("button", { type: "button", class: "btn btn-ghost", onclick: () => confirm(`Arquivar "${r.nome}"?`) && grava({ archived_at: new Date().toISOString() }) }, "Arquivar") : null));
    pinta(); d.append(...[fechaBt(d), h("h2", null, r ? "Editar item" : "Adicionar ao acervo"), temTabela ? null : alertBox("Falta criar a tabela no banco (migration 0045). Até lá, este formulário não salva.", "warn"), f].filter(Boolean));
    if (!temTabela) salvar.disabled = true; d.showModal();
  }

  /* ---------- telas ---------- */
  const irCat = (id) => ctx.go(id ? `/skills?cat=${id}` : "/skills");
  function grade(l) {
    const vis = l.slice(0, mostra);
    return l.length ? h("div", { class: "stack" }, h("div", { class: "ac-grid" }, ...vis.map((x) => cartao(x, l))), l.length > mostra ? h("button", { type: "button", class: "btn btn-ghost ac-mais", onclick: () => { mostra += LOTE; desenha(); } }, `Mostrar mais ${Math.min(LOTE, l.length - mostra)}`) : null) : h("p", { class: "empty" }, "Nada encontrado aqui.");
  }
  function inicio() {
    const bloco = (c) => { const im = c.l.filter((x) => x.img).slice(0, 40), pega = im.length > 3 ? [0, 1, 2, 3].map((i) => im[Math.floor((i * im.length) / 4)]) : im.slice(0, 1);
      return h("button", { type: "button", class: "ac-cat", onclick: () => irCat(c.id) }, h("span", { class: "ac-mos n" + pega.length }, ...(pega.length ? pega.map((x) => h("img", { src: x.img, alt: "", loading: "lazy" })) : c.l[0] ? [capa(c.l[0])] : [])), h("span", { class: "ac-tx" }, h("b", null, c.n, h("em", null, c.l.length)), h("small", null, c.d))); };
    const nov = cats.find((c) => c.id === "novidades");
    return h("div", { class: "stack-lg" },
      h("section", null, h("h2", { class: "ac-h" }, "Categorias"), h("div", { class: "ac-cats" }, ...cats.filter((c) => c !== nov && (c.l.length || priv)).map(bloco))),
      h("section", null, h("h2", { class: "ac-h" }, "Combinações prontas"), h("p", { class: "muted small" }, "Um clique seleciona o conjunto. Depois é só dizer o tema."),
        h("div", { class: "ac-combos" }, ...pub.combos.map((c) => { const its = c.ids.map((i) => porId.get(i)).filter(Boolean); return h("button", { type: "button", class: "ac-combo", onclick: () => { sel = its.map((x) => x.id); guarda("ac-sel", sel); guarda("ac-ped", { ...le("ac-ped", {}), oque: c.pedido }); marca(); montar(); } }, h("span", { class: "ac-tira" }, ...its.map((x) => (x.img ? h("img", { src: x.img, alt: "", loading: "lazy" }) : h("i", null, x.n)))), h("b", null, c.n), h("small", null, c.d)); }))),
      nov?.l.length ? h("section", null, h("h2", { class: "ac-h" }, "Novidades do Opus 5.6"), h("p", { class: "muted small" }, nov.d), h("div", { class: "ac-grid" }, ...nov.l.map((x) => cartao(x, nov.l)))) : null);
  }
  function desenha() {
    parar(); obs?.disconnect(); const q = plano(busca).split(/\s+/).filter(Boolean);
    if (!q.length && !cat) return corpo.replaceChildren(inicio());
    const c = cats.find((k) => k.id === cat), dentro = cat === "favoritos" ? itens.filter((x) => fav.includes(x.id)) : c ? c.l : itens;
    let l = dentro.filter((x) => q.every((t) => x.busca.includes(t))); const gr = (x) => (c && x.c2 === c.id ? x.g2 : x.g), gs = c ? [...new Set(c.l.map(gr).filter(Boolean))] : [];
    if (grupo) l = l.filter((x) => gr(x) === grupo);
    const chip = (v, t, n) => h("button", { type: "button", class: "chip" + (grupo === v ? " on" : ""), "aria-pressed": grupo === v, onclick: () => { grupo = v; mostra = LOTE; desenha(); } }, t, h("sup", null, n));
    const semMac = !priv && c && ["sons", "referencias", "personagens", "transicoes", "titulos", "efeitos", "graficos", "motion"].includes(c.id);
    corpo.replaceChildren(h("div", { class: "stack" + (c?.id === "aivl" ? " ac-altos" : "") },
      h("div", { class: "ac-top" }, h("button", { type: "button", class: "btn btn-ghost btn-sm", onclick: () => { if (cat) irCat(""); else { busca = ""; campoBusca.value = ""; desenha(); } } }, "← Todas"), h("h2", null, c ? c.n : cat === "favoritos" ? "Favoritos" : "Resultados"), h("span", { class: "mono muted small" }, l.length)),
      c ? h("p", { class: "muted" }, c.d) : null, semMac ? avisoMac() : null,
      gs.length > 1 ? h("div", { class: "ac-chips ac-gs" }, chip("", "Tudo", dentro.length), ...gs.map((g) => chip(g, g, c.l.filter((x) => gr(x) === g).length))) : null, grade(l)));
  }
  const avisoMac = () => h("p", { class: "ac-aviso", role: "note" }, "Sons, packs comprados, referências e fichas ficam só no seu Mac. Para ver aqui, abra o painel no Mac pela porta 8090 ou entre uma vez pelo link do túnel, como na AprovaçõeS_.");

  const campoBusca = h("input", { class: "input", type: "search", placeholder: `Buscar em ${itens.length} itens: vermelho, contador, papel...`, "aria-label": "Buscar no acervo", oninput: (e) => { clearTimeout(campoBusca._t); campoBusca._t = setTimeout(() => { busca = e.target.value; mostra = LOTE; desenha(); }, 160); } });
  pagina.append(h("div", { class: "ac-barra" }, campoBusca, h("button", { type: "button", class: "btn btn-ghost", onclick: () => irCat("favoritos") }, "★", h("span", { class: "hide-sm" }, " Favoritos")), h("button", { type: "button", class: "btn", onclick: () => formulario() }, "+ Adicionar")),
    priv || cat ? "" : avisoMac(), corpo, bandeja);
  desenha(); desenhaBandeja();
  window.addEventListener("hashchange", () => { parar(); obs?.disconnect(); }, { once: true });
  return pagina;
}
