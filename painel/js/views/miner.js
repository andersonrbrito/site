import { h, fmtDate, todayISO, dayOf } from "../util.js";
import { pageHead, alertBox, toast, icon, hideable } from "../ui.js";

// MineR_: garimpo de referências (vídeos do Instagram, X etc.). Dados em miner_links / miner_profiles.
const PLAT = { instagram: "Instagram", x: "X / Twitter", tiktok: "TikTok", youtube: "YouTube", outro: "Link" };
const PLAT_TAG = { instagram: "IG", x: "X", tiktok: "TT", youtube: "YT", outro: "↗" };

export function platformOf(url) {
  const u = url.toLowerCase();
  if (/instagram\.com/.test(u)) return "instagram";
  if (/(^|\/\/|\.)(x|twitter)\.com/.test(u)) return "x";
  if (/tiktok\.com/.test(u)) return "tiktok";
  if (/(youtube\.com|youtu\.be)/.test(u)) return "youtube";
  return "outro";
}
export function handleOf(url) {
  const m = url.match(/(?:instagram|x|twitter|tiktok)\.com\/@?([A-Za-z0-9_.]+)/i);
  return m && !["p", "reel", "reels", "i", "status", "tv"].includes(m[1].toLowerCase()) ? "@" + m[1] : null;
}

// Vídeos e thumbs ficam no espelho do ANDY (tools/miner_baixar.py). No Mac (porta 8090) vêm do disco; fora dele, pelo túnel guardado em ap-mac.
const PASTA = "aprovacoes/miner";
const LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) && location.port === "8090";
function baseMidia(query) {
  if (LOCAL) return `/_local/${PASTA}/`;
  let m = ""; try { if (query.mac) localStorage.setItem("ap-mac", query.mac); m = (localStorage.getItem("ap-mac") || "").replace(/\/$/, ""); } catch {}
  return /^https:\/\/[a-z0-9-]+\.trycloudflare\.com$/.test(m) ? `${m}/_local/${PASTA}/` : "";
}
async function listaMidia(base) {
  if (!base) return new Set();
  const lim = new AbortController(), t = setTimeout(() => lim.abort(), 6000);
  const nomes = await fetch(LOCAL ? "/_local/lista/miner" : base + "lista.json", { cache: "no-store", signal: lim.signal }).then((r) => (r.ok ? r.json() : [])).catch(() => []);
  clearTimeout(t);
  return new Set(nomes);
}

// Sem o arquivo do Mac, o post toca no player do próprio Instagram (precisa de um clique no play; alguns com música só abrem no Instagram).
const embedDe = (l) => { const m = l.platform === "instagram" && l.url.match(/instagram\.com\/(?:[\w.]+\/)?(p|reels?|tv)\/([\w-]+)/i); return m ? `https://www.instagram.com/${/^reel/i.test(m[1]) ? "reel" : "p"}/${m[2]}/embed/` : ""; };

export default async function miner({ sb, query, go, refresh }) {
  const base = baseMidia(query);
  const [tem, links, profiles] = await Promise.all([
    listaMidia(base),
    sb.from("miner_links").select("id, url, platform, collection, author, note, idea, target, format, status, saved_at, version").is("archived_at", null).order("saved_at", { ascending: false }).limit(1000),
    sb.from("miner_profiles").select("id, url, platform, handle, display_name, photo, note, followers, checked_at, version").is("archived_at", null).order("handle").limit(200),
  ]);
  if (links.error || profiles.error) return h("div", { class: "page" }, pageHead("Garimpo criativo.", "MineR_"), alertBox("Não foi possível carregar o garimpo. Atualize a página."));

  const all = links.data || [];
  const status = ["inbox", "usado"].includes(query.status) ? query.status : "todos";
  const col = query.col || "";
  const q = (query.q || "").toLowerCase();
  const today = todayISO();
  const collections = [...new Set(all.map((l) => l.collection))].sort();
  const shown = all.filter((l) => (status === "todos" || l.status === status) && (!col || l.collection === col) && (!q || `${l.url} ${l.note} ${l.author || ""}`.toLowerCase().includes(q)));
  const naGrade = !!(query.grade || query.novo);
  const nav = (patch) => { const p = new URLSearchParams({ ...(naGrade && { grade: "1" }), ...(status !== "todos" && { status }), ...(col && { col }), ...(q && { q }), ...patch }); [...p].forEach(([k, v]) => !v && p.delete(k)); go("/miner" + (p.toString() ? "?" + p : "")); };

  // ---- formulário: colar novo link ----
  const urlIn = h("input", { class: "input", name: "url", type: "url", placeholder: "Cole o link do post, reel ou vídeo", required: true, autocomplete: "off" });
  const noteIn = h("input", { class: "input", name: "note", placeholder: "Nota (por que salvou, ideia de uso)", maxlength: 500 });
  const colIn = h("input", { class: "input", name: "collection", list: "miner-cols", value: col || collections[0] || "andersonbrito.mp4", placeholder: "Coleção / perfil" });
  const addForm = h("form", { class: "miner-add", hidden: !query.novo },
    urlIn, noteIn, colIn, h("datalist", { id: "miner-cols" }, ...collections.map((c) => h("option", { value: c }))),
    h("button", { class: "btn", type: "submit" }, "Garimpar"));
  addForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const url = urlIn.value.trim();
    if (!/^https?:\/\//i.test(url)) return toast("Cole um link completo (começando com https://).", { kind: "err" });
    const btn = addForm.querySelector("button"); btn.disabled = true;
    const { error } = await sb.from("miner_links").insert({ url, platform: platformOf(url), author: handleOf(url), note: noteIn.value.trim(), collection: colIn.value.trim() || "andersonbrito.mp4" });
    btn.disabled = false;
    if (error) return toast(/duplicate|unique/i.test(error.message) ? "Esse link já está no garimpo." : "Não foi possível salvar o link.", { kind: "err" });
    toast("Link garimpado."); refresh();
  });

  // ---- ações nos cards (com controle de versão) ----
  const setLink = async (l, patch, ok) => {
    const { data, error } = await sb.from("miner_links").update(patch).eq("id", l.id).eq("version", l.version).select("id").maybeSingle();
    if (error || !data) return toast("O link mudou enquanto você olhava. Recarregue.", { kind: "err" });
    toast(ok); refresh();
  };

  const temVideo = (l) => tem.has(l.id + ".mp4") || !!embedDe(l);
  // thumb do disco; se não houver, busca a capa salva no link só quando o card aparece (a lista inteira pesava uns 10 MB do Supabase por visita)
  let fila = [], timer;
  const buscaCapas = async () => {
    const lote = fila.splice(0, 40); if (!lote.length) return;
    const { data } = await sb.from("miner_links").select("id, thumbnail_url").in("id", lote.map((x) => x.id));
    (data || []).forEach((d) => { const im = lote.find((x) => x.id === d.id)?.im; if (im && d.thumbnail_url) im.src = d.thumbnail_url; });
    if (fila.length) buscaCapas();
  };
  const olho = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    olho.unobserve(e.target); fila.push({ id: e.target.dataset.capa, im: e.target });
    clearTimeout(timer); timer = setTimeout(buscaCapas, 80);
  }), { rootMargin: "300px" });
  const imgThumb = (l) => {
    if (tem.has(l.id + ".jpg")) return h("img", { src: `${base}${l.id}.jpg`, alt: "", loading: "lazy" });
    const im = h("img", { alt: "", referrerpolicy: "no-referrer", dataset: { capa: l.id }, onerror: (e) => e.target.remove() });
    olho.observe(im); return im;
  };

  const card = (l) => h("article", { class: "mcard" + (l.status === "usado" ? " used" : "") },
    h("header", null, h("span", { class: "ptag p-" + l.platform }, PLAT_TAG[l.platform]), h("span", { class: "mono" }, PLAT[l.platform]),
      h("button", { class: "x", type: "button", title: "Arquivar", "aria-label": "Arquivar link", onclick: () => setLink(l, { archived_at: new Date().toISOString() }, "Link arquivado.") }, "×")),
    h("a", { class: "thumb", ...(temVideo(l) ? { href: "#/miner?v=" + l.id } : { href: l.url, target: "_blank", rel: "noopener" }) },
      imgThumb(l), temVideo(l) && h("span", { class: "play" }, "▶"), h("span", { class: "open mono" }, temVideo(l) ? "Assistir" : "Abrir ↗")),
    h("div", { class: "mbody" },
      h("div", { class: "mono mcol" }, h("i"), l.collection, l.author && h("span", { class: "muted" }, " · ", l.author)),
      l.note && h("p", { class: "mnote" }, l.note),
      l.idea && h("p", { class: "midea" }, h("b", null, "Recriar: "), l.idea),
      (l.target || l.format) && h("div", { class: "flex", style: { gap: "6px", marginTop: "6px" } }, l.target && h("span", { class: "chip accent" }, "@" + l.target), l.format && h("span", { class: "chip" }, l.format))),
    h("footer", null, h("span", { class: "mono muted" }, fmtDate(dayOf(l.saved_at), false)),
      l.status === "usado"
        ? h("button", { class: "mono link", type: "button", onclick: () => setLink(l, { status: "inbox" }, "Voltou pro inbox.") }, "↶ Voltar")
        : h("button", { class: "mono link", type: "button", onclick: () => setLink(l, { status: "usado" }, "Marcado como usado.") }, "Marcar usado"),
      h("button", { class: "mono link danger", type: "button", onclick: () => setLink(l, { archived_at: new Date().toISOString() }, "Excluído do garimpo.") }, "Excluir")));

  // ---- perfis de referência: link, nome, @ e foto (automática pelo @ ou colada com Cmd+V) ----
  const autoPhoto = (url, handle) => { const hd = (handle || "").replace(/^@/, ""), pl = platformOf(url); return hd && ["instagram", "x", "tiktok", "youtube"].includes(pl) ? `https://unavatar.io/${pl === "x" ? "x" : pl}/${hd}` : null; };
  let photo = null;
  const profIn = h("input", { class: "input", type: "url", placeholder: "Link do perfil (Instagram, X…)", required: true });
  const nameIn = h("input", { class: "input", placeholder: "Nome do perfil", maxlength: 120 });
  const atIn = h("input", { class: "input", placeholder: "@usuario", maxlength: 60 });
  const prevImg = h("img", { alt: "", hidden: true, referrerpolicy: "no-referrer", onerror: (e) => { e.target.hidden = true; } });
  const showPhoto = (src) => { photo = src; prevImg.hidden = !src; if (src) prevImg.src = src; };
  const fillAuto = () => { const url = profIn.value.trim(); if (!url) return; if (!atIn.value) atIn.value = handleOf(url) || ""; if (!photo || photo.startsWith("https://unavatar.io/")) showPhoto(autoPhoto(url, atIn.value)); };
  profIn.addEventListener("change", fillAuto); atIn.addEventListener("change", fillAuto);
  const drop = h("div", { class: "photodrop", tabindex: 0, title: "Clique aqui e cole a foto (Cmd+V)" }, prevImg, h("span", { class: "muted small" }, "Foto: sai sozinha pelo @ ou clique aqui e cole (Cmd+V)"));
  drop.addEventListener("paste", (e) => {
    const file = [...(e.clipboardData?.items || [])].find((i) => i.type.startsWith("image/"))?.getAsFile();
    if (!file) return toast("Nada de imagem na área de transferência.", { kind: "err" });
    e.preventDefault();
    const img = new Image(); img.onload = () => {
      const c = document.createElement("canvas"), n = 160, sz = Math.min(img.width, img.height); c.width = c.height = n;
      c.getContext("2d").drawImage(img, (img.width - sz) / 2, (img.height - sz) / 2, sz, sz, 0, 0, n, n);
      showPhoto(c.toDataURL("image/jpeg", 0.85)); URL.revokeObjectURL(img.src);
    }; img.src = URL.createObjectURL(file);
  });
  const profForm = h("form", { class: "stack", style: { marginTop: "10px" } }, profIn, nameIn, atIn, drop, h("button", { class: "btn btn-ghost btn-sm", type: "submit" }, "+ Adicionar perfil"));
  profForm.addEventListener("submit", async (e) => {
    e.preventDefault(); fillAuto();
    const url = profIn.value.trim();
    if (!/^https?:\/\//i.test(url)) return toast("Cole o link completo do perfil.", { kind: "err" });
    const handle = atIn.value.trim() ? "@" + atIn.value.trim().replace(/^@/, "") : handleOf(url) || url.replace(/^https?:\/\//, "");
    const { error } = await sb.from("miner_profiles").insert({ url, platform: platformOf(url), handle, display_name: nameIn.value.trim() || null, photo });
    if (error) return toast(/duplicate|unique/i.test(error.message) ? "Perfil já está na lista." : "Não foi possível salvar o perfil.", { kind: "err" });
    toast("Perfil adicionado."); refresh();
  });
  const profRow = (p) => h("a", { class: "mprof", href: p.url, target: "_blank", rel: "noopener" },
    p.photo || autoPhoto(p.url, p.handle) ? h("img", { src: p.photo || autoPhoto(p.url, p.handle), alt: "", loading: "lazy", referrerpolicy: "no-referrer", onerror: (e) => e.target.replaceWith(h("span", { class: "av" })) }) : h("span", { class: "av" }),
    h("div", { class: "grow", style: { minWidth: 0 } }, h("div", { class: "truncate" }, p.display_name || p.handle), h("div", { class: "muted small truncate" }, p.handle, p.followers != null ? ` · ${p.followers >= 1e6 ? (p.followers / 1e6).toFixed(1).replace(".", ",") + " mi" : p.followers >= 1e3 ? Math.round(p.followers / 1e3) + " mil" : p.followers} seguidores` : "")));

  // ---- feed (padrão): rola e assiste, vídeos baixados por tools/miner_baixar.py ----
  if (!naGrade) return reelMode({ sb, base, tem, inicio: query.v, all: shown, collections, nav, refresh, perfis: profiles.data || [] });

  const savedToday = all.filter((l) => dayOf(l.saved_at) === today).length;
  const last7 = [...Array(7)].map((_, i) => { const d = new Date(); d.setDate(d.getDate() - 6 + i); const k = todayISO(d); return all.filter((l) => dayOf(l.saved_at) === k).length; });
  const maxBar = Math.max(1, ...last7);
  const count = (s) => all.filter((l) => s === "todos" || l.status === s).length;
  const searchIn = h("input", { class: "input", type: "search", placeholder: "⌕ buscar por link ou nota", value: query.q || "" });
  searchIn.addEventListener("keydown", (e) => { if (e.key === "Enter") nav({ q: searchIn.value.trim() }); });

  return h("div", { class: "page miner" },
    h("div", { class: "miner-grid" },
      h("aside", { class: "miner-side" },
        h("div", { class: "mono" }, "Links minerados"),
        h("div", { class: "big" }, String(all.length).padStart(2, "0")),
        h("div", { class: "mono accent" }, `+${savedToday} garimpados hoje`),
        h("div", { class: "bars7" }, ...last7.map((n) => h("i", { style: { height: `${8 + (n / maxBar) * 34}px` }, title: `${n} links` }))),
        h("div", { class: "mono", style: { marginTop: "22px" } }, "Perfis de referência"),
        h("div", { class: "mprofiles" }, ...(profiles.data || []).map(profRow)),
        profForm),
      h("section", null,
        h("div", { class: "page-head" },
          h("div", null, h("div", { class: "mono eyebrow" }, "// biblioteca de referências"), h("h1", null, "Garimpo criativo.")),
          h("button", { class: "btn btn-ghost", type: "button", onclick: () => nav({ grade: "" }) }, "▶ Feed"),
          h("button", { class: "btn", type: "button", onclick: () => { addForm.hidden = !addForm.hidden; if (!addForm.hidden) urlIn.focus(); } }, "Colar novo link ↗")),
        addForm,
        (() => { const ideas = all.filter((l) => l.idea && l.status !== "usado").slice(0, 6); return ideas.length ? hideable("miner_replicar", h("section", { class: "panel", style: { marginBottom: "16px" } },
          h("div", { class: "panel-head" }, h("span", { class: "pd", style: { background: "var(--accent)" } }), h("h2", { class: "grow" }, "Pra replicar hoje"), h("span", { class: "muted small" }, "copiar o que funciona e melhorar com o seu gosto")),
          h("div", { class: "panel-body" }, h("div", { class: "mcards" }, ...ideas.map(card))))) : null; })(),
        h("div", { class: "mfilters" },
          ...["todos", "inbox", "usado"].map((s) => h("button", { type: "button", class: "chip" + (status === s ? " on" : ""), onclick: () => nav({ status: s === "todos" ? "" : s }) }, s[0].toUpperCase() + s.slice(1), h("sup", null, count(s)))),
          h("div", { class: "grow" }), searchIn),
        shown.length ? h("div", { class: "mcards" }, ...shown.map(card))
          : h("p", { class: "empty" }, all.length ? "Nada com esse filtro." : "Nenhum link ainda. Cole o primeiro em “Colar novo link”."))));
}

let somLigado = false;

async function reelMode({ sb, base, tem, inicio, all, collections, nav, refresh, perfis = [] }) {
  const fotoDe = (l) => {
    const hd = (l.author || "").replace(/^@/, "").toLowerCase();
    const p = perfis.find((q) => (q.handle || "").replace(/^@/, "").toLowerCase() === hd);
    if (p?.photo) return p.photo;
    const pl = l.platform === "twitter" ? "x" : l.platform;
    return hd && ["instagram", "x", "tiktok", "youtube"].includes(pl) ? `https://unavatar.io/${pl}/${hd}` : null;
  };
  const passa = (d) => feed.scrollBy({ top: d * feed.clientHeight, behavior: "smooth" });
  const noMac = (l) => tem.has(l.id + ".mp4");
  const itens = all.filter((l) => noMac(l) || embedDe(l));
  const copias = new Map();
  const pegaCopia = async (l) => {
    if (copias.has(l.id)) return copias.get(l.id);
    if (!noMac(l)) return "";
    const t = await fetch(base + l.id + ".txt").then((r) => (r.ok ? r.text() : "")).then((x) => x.trim()).catch(() => "");
    copias.set(l.id, t); return t;
  };
  const tirar = (slide) => { const prox = slide.nextElementSibling || slide.previousElementSibling; slide.remove(); prox?.scrollIntoView({ behavior: "smooth" }); if (!feed.querySelector(".rslide")) refresh(); };
  const update = async (l, patch) => {
    const { data, error } = await sb.from("miner_links").update(patch).eq("id", l.id).eq("version", l.version).select("id, version").maybeSingle();
    if (error || !data) { toast("O link mudou enquanto você olhava. Recarregue.", { kind: "err" }); return false; }
    l.version = data.version; return true;
  };

  const botao = (ic, rot, fn, extra = "") => h("button", { class: "rbtn " + extra, type: "button", "aria-label": rot, onclick: (e) => { e.stopPropagation(); fn(e); } }, h("span", { class: "ri" }, ic), h("small", null, rot));

  const slide = (l) => {
    const mac = noMac(l);
    const v = !mac ? h("div", { style: { position: "absolute", left: "0", right: "66px", top: "0", bottom: "0", display: "flex", alignItems: "center" } }) : h("video", { "data-src": base + l.id + ".mp4", "data-poster": tem.has(l.id + ".jpg") && base + l.id + ".jpg", loop: true, playsinline: true, muted: true, preload: "none" });
    if (mac) v.muted = true;
    const legenda = h("p", { class: "rcopy" }, l.note || "");
    const s = h("section", { class: "rslide" },
      v,
      h("div", { class: "rinfo", style: mac ? {} : { display: "none" } }, h("div", { class: "rautor" }, fotoDe(l) ? h("img", { class: "ravatar", src: fotoDe(l), alt: "", loading: "lazy", onerror: (e) => e.target.remove() }) : null, h("b", null, l.author || PLAT[l.platform])), h("span", { class: "rcol" }, l.collection), legenda),
      h("div", { class: "rside" },
        botao("♥", "Curtir", () => escolherCategoria(l, s), "like"),
        botao("⧉", "Copy", async () => {
          const t = await pegaCopia(l);
          try { await navigator.clipboard.writeText(t || l.url); toast(t ? "Copy copiada." : "Sem copy, copiei o link."); } catch { toast("Não deu pra copiar.", { kind: "err" }); }
        }),
        mac && botao("↓", "Baixar", async () => {
          const nome = `${(l.author || "garimpo").replace("@", "")}_${l.id.slice(0, 6)}.mp4`;
          let href = base + l.id + ".mp4";
          if (!LOCAL) { // de outro endereço o navegador ignora "download": baixa e entrega como arquivo
            const blob = await fetch(href).then((r) => (r.ok ? r.blob() : null)).catch(() => null);
            if (!blob) return toast("Não foi possível baixar.", { kind: "err" });
            href = URL.createObjectURL(blob); setTimeout(() => URL.revokeObjectURL(href), 60000);
          }
          const a = h("a", { href, download: nome }); document.body.append(a); a.click(); a.remove();
        }),
        botao("↗", "Abrir", () => window.open(l.url, "_blank", "noopener")),
        botao("✕", "Excluir", async () => {
          if (!(await update(l, { archived_at: new Date().toISOString() }))) return;
          if (LOCAL) [".mp4", ".txt", ".jpg"].forEach((x) => fetch(base + l.id + x, { method: "DELETE" }).catch(() => {}));
          toast("Excluído do garimpo."); tirar(s);
        }, "del")),
      mac && h("div", { class: "rsom" }, "🔇"));
    if (!mac) {
      s.liga = () => { if (!v.firstChild) v.append(h("iframe", { src: embedDe(l), title: `Post de ${l.author || "Instagram"}`, allow: "autoplay; encrypted-media; fullscreen", scrolling: "no", style: { width: "100%", height: "100%", border: "0", background: "#fff" } })); };
      s.desliga = () => { if (v.contains(document.activeElement)) document.activeElement.blur(); v.replaceChildren(); };
      return s;
    }
    s.carrega = () => pegaCopia(l).then((t) => { if (t) legenda.textContent = t; });
    s.addEventListener("click", () => {
      if (v.muted) { somLigado = true; feed.querySelectorAll("video").forEach((x) => (x.muted = false)); s.querySelector(".rsom").textContent = "🔊"; return; }
      v.paused ? v.play() : v.pause();
    });
    return s;
  };

  // curtir = mandar pra uma categoria (coleção)
  const escolherCategoria = (l, s) => {
    const nova = h("input", { class: "input", placeholder: "Nova categoria" });
    const fechar = () => dlg.remove();
    const mandar = async (c) => {
      if (!c) return;
      if (!(await update(l, { collection: c }))) return;
      l.collection = c; s.querySelector(".rcol").textContent = c; s.querySelector(".like").classList.add("on");
      if (!collections.includes(c)) collections.push(c);
      toast(`Mandado pra ${c}.`); fechar();
    };
    const dlg = h("div", { class: "rdlg", onclick: (e) => e.target === dlg && fechar() },
      h("div", { class: "rdlg-box" }, h("h3", null, "Mandar pra qual categoria?"),
        h("div", { class: "rcats" }, ...collections.map((c) => h("button", { type: "button", class: "chip" + (c === l.collection ? " on" : ""), onclick: () => mandar(c) }, c))),
        h("form", { class: "flex", style: { gap: "8px", marginTop: "12px" }, onsubmit: (e) => { e.preventDefault(); mandar(nova.value.trim()); } }, nova, h("button", { class: "btn btn-sm" }, "Mandar"))));
    document.body.append(dlg); nova.focus();
  };

  const feed = h("div", { class: "rfeed" }, ...itens.map(slide));
  // toca sozinho o vídeo que está na tela, pausa os outros, pré-carrega o próximo
  const prepara = (x) => {
    if (!x) return;
    if (x.liga) return x.liga();
    const v = x.querySelector("video"); if (!v || v.src) return;
    x.carrega(); if (v.dataset.poster) v.poster = v.dataset.poster;
    v.src = v.dataset.src; v.preload = "auto";
  };
  const io = new IntersectionObserver((ents) => [...ents].sort((a, b) => a.isIntersecting - b.isIntersecting).forEach((e) => {
    const s = e.target, v = s.querySelector("video");
    if (!e.isIntersecting) return s.desliga ? s.desliga() : v.pause();
    prepara(s); prepara(s.nextElementSibling);
    if (!v) return;
    v.muted = !somLigado; v.currentTime = 0; v.play().catch(() => { v.muted = true; v.play().catch(() => {}); });
  }), { root: feed, threshold: 0.6 });
  feed.querySelectorAll(".rslide").forEach((s) => io.observe(s));
  // aberto pela grade: começa no vídeo clicado
  const ini = itens.findIndex((l) => l.id === inicio);
  prepara(feed.children[Math.max(0, ini)]);
  if (ini > 0) { const vai = (n) => (feed.clientHeight ? feed.children[ini].scrollIntoView({ block: "nearest" }) : n && requestAnimationFrame(() => vai(n - 1))); requestAnimationFrame(() => vai(60)); }
  const tecla = (e) => {
    if (!document.body.contains(feed)) return document.removeEventListener("keydown", tecla);
    if (document.querySelector(".rdlg") || /INPUT|TEXTAREA/.test(document.activeElement?.tagName)) return;
    if (["ArrowDown", "ArrowUp", "j", "k"].includes(e.key)) { e.preventDefault(); passa(["ArrowDown", "j"].includes(e.key) ? 1 : -1); }
  };
  document.addEventListener("keydown", tecla);

  return h("div", { class: "page miner-reel" },
    h("div", { class: "rtop" }, h("span", { class: "mono" }, `MineR_ · ${itens.length} vídeos${tem.size ? "" : " · direto do Instagram"}`), h("div", { class: "grow" }),
      h("button", { class: "btn btn-ghost btn-sm", type: "button", onclick: () => nav({ grade: "1" }) }, "▦ Grade e links")),
    itens.length ? h("div", { class: "rwrap" }, feed, h("div", { class: "rnav" }, botao("▲", "Anterior", () => passa(-1)), botao("▼", "Próximo", () => passa(1)))) : h("p", { class: "empty" }, "Nenhum vídeo por aqui ainda. Veja em Grade e links."));
}
