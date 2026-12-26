#!/usr/bin/env python3
"""AcervO_: monta o catálogo e os exemplos leves do painel.

  python3 tools/acervo_sync.py            tudo (só gera o que falta)
  python3 tools/acervo_sync.py publico    só o que vai para o site
  python3 tools/acervo_sync.py mac        só o que fica no Mac

PÚBLICO (repositório): painel/acervo/publico.json + miniaturas do que é nosso ou de licença livre.
MAC (nunca no Git): BANCO DE MIDIA/aprovacoes/acervo/ com privado.json e prévias de packs comprados,
sons, referências de terceiros e fichas de personagem. O painel lê por /_local/aprovacoes/acervo/.
Os textos ficam em tools/acervo_textos.py. Para regerar um exemplo, apague a miniatura e rode de novo.
"""
from urllib.parse import unquote
import csv, html, json, os, re, subprocess, tempfile, sys, glob, unicodedata, datetime
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import acervo_textos as T, acervo_aivl as A

SITE = Path(__file__).resolve().parent.parent
PUB = SITE / "painel/acervo"; MAC = Path("/Volumes/ANDY 1TB/BANCO DE MIDIA/aprovacoes/acervo")
KIT = Path("/Volumes/ANDY 1TB/1. RENDERIZADOS/_editar-com-claude/kit/pacote-de-edicao")
PEN = Path("/Volumes/PEN 128GB"); MAT = Path("/Volumes/ANDY 1TB/MATERIAL"); REF = Path("/Volumes/ANDY 1TB/BANCO DE MIDIA/REFERENCIAS")
KITR = KIT.parent; ECC = KITR.parent  # kit completo e pasta da aula e dos packs de som
GAR = Path("/Volumes/ANDY 1TB/BANCO DE MIDIA/garimpo"); PERS = Path("/Volumes/ANDY 1TB/anderson_Os/02_personagens"); LEMO = Path.home() / "lemo-opuscar/styles"
AIVL = Path("/Volumes/ANDY 1TB/BANCO DE MIDIA/AI-VIDEO-LIBRARY"); AIVS = AIVL.with_name("AI-VIDEO-SKILLS")
FUNDO = (22, 25, 26); falhas = []; tarefas = []
VID = (".mp4", ".mov", ".webm", ".gif"); AUD = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".aif", ".aiff")

def slug(s): return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip("-")
def arqs(d, exts): return sorted((p for p in Path(d).iterdir() if p.is_file() and not p.name.startswith("._") and p.suffix.lower() in exts), key=lambda p: [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", p.name)]) if Path(d).is_dir() else []
def espalha(l, n): return l if len(l) <= n else [l[int(i * len(l) / n)] for i in range(n)]
def curto(p): return str(p).replace(str(Path.home()), "~")
def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", *map(str, a)], capture_output=True, text=True, timeout=240)
    if r.returncode: raise RuntimeError(r.stderr.strip()[-200:])
def dur(p):
    try: return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True, timeout=60).stdout.strip() or 0)
    except Exception: return 0
def alfa(p): return ["-c:v", "libvpx-vp9"] if Path(p).suffix == ".webm" else []
def agenda(saida, fn):
    """Enfileira a geração do exemplo; devolve o nome do arquivo. Já existe: não refaz."""
    if not saida.exists() and all(saida != t[0] for t in tarefas): tarefas.append((saida, fn))
    return saida.name

def img(orig, dest, w=480, recorte=None, fundo=FUNDO):
    def go():
        im = Image.open(orig); im = im.convert("RGBA"); 
        if recorte: im = im.crop(recorte)
        bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); bg = bg.convert("RGB"); bg.thumbnail((w, 720)); bg.save(dest, "WEBP", quality=76)
    return agenda(dest, go)

def quadro(orig, dest, t=None, filtro=""):
    def go():
        tt = t if t is not None else dur(orig) * .45; tmp = dest.with_suffix(".tmp.png")
        ff("-ss", f"{tt:.2f}", *alfa(orig), "-i", orig, "-frames:v", 1, "-vf", (filtro + "," if filtro else "") + "scale=480:-2", tmp)
        im = Image.open(tmp).convert("RGBA"); bg = Image.new("RGBA", im.size, FUNDO + (255,)); bg.alpha_composite(im); bg.convert("RGB").save(dest, "WEBP", quality=74); tmp.unlink()
    return agenda(dest, go)

def clipe(orig, dest, t=0, seg=4, filtro="", w=360):
    def go():
        tmp = dest.with_suffix(".tmp.mp4"); f = (filtro + "," if filtro else "") + f"fps=15,scale={w}:-2,format=rgba"
        ff("-ss", t, *alfa(orig), "-t", seg, "-i", orig, "-filter_complex", f"[0:v]{f},split[a][b];[a]drawbox=c=0x16191a:t=fill:replace=1[bg];[bg][b]overlay=format=auto,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p",
           "-an", "-c:v", "libx264", "-preset", "fast", "-crf", 31, "-movflags", "+faststart", tmp); tmp.rename(dest)
    return agenda(dest, go)

def folha(origs, dest, cols=3, cel=(240, 150)):
    """Folha com um quadro de cada amostra, para bater o olho no conjunto."""
    def go():
        n = len(origs); lin = -(-n // cols); W = Image.new("RGB", (cols * cel[0], lin * cel[1]), FUNDO); ok = 0
        for i, o in enumerate(origs):
            try:
                if o.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"): im = Image.open(o).convert("RGB")
                else:
                    tmp = dest.with_suffix(f".{i}.png"); ff("-ss", f"{dur(o) * .5:.2f}", "-i", o, "-frames:v", 1, "-vf", "scale=480:-2", tmp); im = Image.open(tmp).convert("RGB"); tmp.unlink()
                r = max((cel[0] - 4) / im.width, (cel[1] - 4) / im.height); im = im.resize((round(im.width * r), round(im.height * r)))
                x0, y0 = (im.width - cel[0] + 4) // 2, (im.height - cel[1] + 4) // 2; W.paste(im.crop((x0, y0, x0 + cel[0] - 4, y0 + cel[1] - 4)), (i % cols * cel[0] + 2, i // cols * cel[1] + 2)); ok += 1
            except Exception as e: falhas.append(f"{o.name}: {str(e)[:80]}")
        if not ok: raise RuntimeError("nenhuma amostra abriu")
        W.save(dest, "WEBP", quality=72)
    return agenda(dest, go)

def sequencia(origs, dest, cada=1.4):
    """Clipe com um trecho de cada amostra, um atrás do outro."""
    def go():
        ent, fl = [], ""
        for i, o in enumerate(origs):
            d = dur(o); ent += ["-ss", f"{max(0, d * .3 - .2):.2f}", "-t", cada, "-i", o]
            fl += f"[{i}:v]fps=15,scale=360:204:force_original_aspect_ratio=increase,crop=360:204,setsar=1,format=yuv420p[v{i}];"
        tmp = dest.with_suffix(".tmp.mp4")
        ff(*ent, "-filter_complex", fl + "".join(f"[v{i}]" for i in range(len(origs))) + f"concat=n={len(origs)}:v=1[v]", "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", 31, "-movflags", "+faststart", tmp); tmp.rename(dest)
    return agenda(dest, go)

def som(orig, dest, ini=0, seg=5):
    def go():
        tmp = dest.with_suffix(".tmp.mp3"); d = dur(orig); i = ini if d > ini + seg else 0
        ff("-ss", i, "-t", seg, "-i", orig, "-vn", "-ac", 1, "-b:a", "64k", "-af", f"afade=t=out:st={max(0.1, min(seg, d - i or seg) - .4):.2f}:d=0.4", tmp); tmp.rename(dest)
    return agenda(dest, go)

def item(c, sl, n, d, g="", q="", u="", p="", l="", i="", v="", st="", ex="", **k):
    o = dict(id=f"{c}-{sl}", c=c, n=n, d=d, g=g, q=q, u=u, p=curto(p) if p else "", l=l, i=i, v=v, st=st, ex=ex, **k)
    return {a: b for a, b in o.items() if b not in ("", None, [])}

def dados_kit():
    """Prompts e tipos da área do comprador (acesso/dados.js)."""
    return json.loads(subprocess.run(["node", "-e", f"console.log(JSON.stringify(require({json.dumps(str(SITE / 'acesso/dados.js'))})))"], capture_output=True, text=True, check=True).stdout)

def aivl():
    """AI Video Library (MIT): tudo do clone em BANCO DE MIDIA. A prévia animada e o som vêm do site aberto da biblioteca.
    c = categoria do tipo da peça; c2/g2 = coleção "AI Video Library", que mostra o conjunto inteiro por seção."""
    if not (AIVL / "data.js").exists(): sys.exit("AI Video Library não encontrada em " + str(AIVL))
    s = (AIVL / "data.js").read_text(); D = json.loads(s[s.index("{"):].rstrip().rstrip(";")); S = D["sections"]; L = []; web = "https://aaryan6.github.io/ai-video-library/"
    tx = {a: (b, c) for a, b, c in (l.split("|") for l in A.TXT.strip().splitlines())}; tx.update({"asset-round-" + a: (b, "") for a, b in (l.split("|") for l in A.RED.splitlines())})
    def texto(x):
        i = x["id"].removeprefix("anim-")
        if i not in tx: falhas.append("AI Video Library sem texto: " + x["id"])
        return tx.get(i, (x["title"], x.get("desc", "")))
    def mini(rel, nome, fundo=FUNDO):
        if not rel: return ""
        f = AIVL / rel; dest = PUB / f"aivl-{nome}.webp"
        if f.suffix != ".svg": return img(f, dest, 300, fundo=fundo)
        def go():
            # navegador sem janela: o pymupdf ignora clip-path e deixa um quadrado atrás da cabeça
            nav = sorted((Path.home() / "Library/Caches/ms-playwright").glob("chromium_headless_shell-*/*/chrome-headless-shell"))[-1]
            _, _, w, a = map(float, re.search(r'viewBox="([^"]+)"', f.read_text())[1].split()); w, a = 300, round(300 * a / w)
            with tempfile.TemporaryDirectory() as td:
                pg = Path(td) / "p.html"; pg.write_text(f'<body style="margin:0;background:rgb{fundo}"><img src="{f.as_uri()}" width="{w}" style="display:block">')
                subprocess.run([str(nav), "--allow-file-access-from-files", f"--window-size={w},{a}", f"--screenshot={td}/p.png", pg.as_uri()], check=True, capture_output=True, timeout=60)
                im = Image.open(f"{td}/p.png").convert("RGB"); im.thumbnail((300, 533)); im.save(dest, "WEBP", quality=78)
        return agenda(dest, go)
    usa = lambda x: f'Use "{x["title"]}" (id {x["id"]}) da AI Video Library. Copie para o projeto com: python3 "{AIVL}/skill/scripts/lib.py" use {x["id"]} ./projeto'
    onde = {"speaker": "por cima de quem fala", "full": "tela cheia"}; PAPEL = (240, 233, 216)
    def por(c, x, g, g2, q, u, d=None, fundo=FUNDO, **k):
        n, dt = texto(x); viva = x.get("live"); h = ""
        if viva: h = web + viva["page"] + (f"#a={viva['a']}&b={viva['b']}" if viva["b"] else "")
        L.append(item(c, "aivl-" + x["id"], n, d or dt, g, q, u, AIVL / x["path"], web + x["url"] if x.get("url") else h.split("#")[0], mini(x.get("poster") or next(iter(x.get("previews") or []), ""), x["id"], fundo), k=x["title"], h=h, c2="aivl", g2=g2, **k))
    for x in S["animations"]:
        g, q = A.TIPOS[x["type"]]; por("transicoes" if x["type"] == "transition" else "motion", x, "AI Video Library" if x["type"] == "transition" else g, "Animações: " + g.lower(), f"{q}; {onde[x['where']]}", usa(x) + ". Troque textos, tempos e cores no bloco CONFIG do arquivo.")
    for x in S["captions"]:
        por("lettering", x, "AI Video Library", "Letreiros", f"frase de destaque, {onde.get(x['where'], 'tela cheia')}; {A.ESTILO_LEG[x['style']]}", usa(x) + ". Só em frase de destaque: a legenda da fala continua no pack oficial.")
    for x in S["themes"]:
        por("estilos", x, "AI Video Library", "Estilos completos", "dar a mesma cara ao vídeo inteiro", usa(x) + f'. Antes, leia "{AIVL / x["spec"]}" com cores, letras, tempos e o que evitar.')
    for x in S["backgrounds"]:
        por("graficos", x, "Fundos AI Video Library", "Fundos", "fundo animado" if x["kind"] == "animated" else "fundo parado", usa(x) + ".")
    for x in S["assets"]:
        red = x["pack"] == "Round Photos"; d = None
        if red:
            m = re.search(r"match-cut circle\. ?(.*?)\s*Source: (\S+)", x["desc"], re.S) or re.search(r"^(.*?)\s*Source: (\S+)", x["desc"], re.S); lic = m[1].replace("CC0, free to use.", "Licença CC0, uso livre.").replace("Public domain, free to use.", "Domínio público, uso livre.").replace("NASA picture (credit: ", "Imagem da NASA, uso livre com crédito: ").replace("), free to use.", ".").replace("A scientific simulation, not a photo. ", "Simulação científica, não é foto. ")
            d = f"{'Imagem' if 'simula' in lic.lower() else 'Foto real'} em 1080x1920 com o círculo sempre no mesmo ponto. {lic} Fonte: {m[2]}"
        por("graficos", x, {"Round Photos": "Fotos redondas", "Cartoon People": "Personagens em cartum", "Editorial Collage": "Recortes"}[x["pack"]], {"Round Photos": "Fotos redondas", "Cartoon People": "Personagens em cartum", "Editorial Collage": "Recortes"}[x["pack"]],
            "corte por forma: troque de foto e o círculo não sai do lugar" if red else "camada sobre o vídeo", usa(x) + ".", d, FUNDO if red else PAPEL)
    for x in S["sfx"]:
        por("sons", x, "Efeitos AI Video Library", "Efeitos sonoros", A.SOM_G[x["category"]].lower(), usa(x) + ".", f"Efeito de {x['dur']:.1f} s criado por código, livre para usar.".replace(".", ",", 1), s=[dict(n=texto(x)[0], f=web + x["path"])])
    for x in S["music"]:
        por("sons", x, "Trilhas AI Video Library", "Trilhas", "trilha " + A.MUS_G[x["category"]], usa(x) + ".", f"Trilha sem voz feita com IA, {int(x['dur'] // 60)}min{int(x['dur'] % 60):02d}s.", s=[dict(n=texto(x)[0], f=web + x["path"])])
    for x in D["skills"]:
        n, d = texto(x); pasta = Path.home() / ".claude/skills" / x["folder"]; ok = (pasta / "SKILL.md").exists(); pasta = pasta if ok else AIVS / x["folder"]
        st = {"omni-flow": "falta seu login", "gemini-tts": "falta a chave"}.get(x["folder"], "instalado") if ok else "instalar"
        if not (pasta / "SKILL.md").exists(): falhas.append("skill não baixada: " + x["folder"])
        L.append(item("skills", "aivl-" + x["slug"], n, d, "AI Video Library", "", f"Use a skill {x['folder']}." if ok else f'Siga a skill em "{pasta}/SKILL.md".', pasta, x["url"], mini(x.get("poster"), x["id"]), st=st, ex=x["try"], k=x["title"], r="Precisa de: " + x["needs"], c2="aivl", g2="Skills"))
    L.append(item("skills", "aivl-biblioteca", "AI Video Library", "Skill que procura e copia qualquer peça da biblioteca: letreiros, animações, estilos, fundos, recortes, sons e trilhas. Traz dicas de design para vídeo vertical.", "AI Video Library", "montar um vídeo com várias peças da biblioteca", f'Siga "{AIVL}/skill/SKILL.md" e "{AIVL}/skill/DESIGN-TIPS.md" para escolher e copiar as peças.', AIVL / "skill", web, mini(S["themes"][0]["poster"] if S["themes"][0].get("poster") else S["themes"][0]["previews"][0], "biblioteca"), k="ai-video-library", c2="aivl", g2="Skills"))
    esp = sum(map(len, S.values())) + len(D["skills"]) + 1
    if len(L) != esp: falhas.append(f"AI Video Library: {len(L)} itens, esperado {esp}")
    return L

def publico():
    PUB.mkdir(parents=True, exist_ok=True); L = []
    for s, n, g, d, q, u, l in T.NOVIDADES: L.append(item("novidades", s, n, d, g, q, u, l=l, ex=u))
    # estilos em código (lemo-opuscar, MIT)
    for ln in T.LEMO.strip().splitlines():
        s, n, d, q = ln.split("|"); dr = LEMO / s; st = json.loads((dr / "style.json").read_text()) if (dr / "style.json").exists() else {}
        L.append(item("estilos", s, n, d, T.GRUPO_LEMO.get(st.get("category_en"), "Outros"), q, f"Use a skill lemo-opuscar no estilo {s} ({st.get('en', '')}).", dr, "https://github.com/lemomo-ai/lemo-opuscar",
                      img(dr / "poster.jpg", PUB / f"est-{s}.webp") if (dr / "poster.jpg").exists() else "", k=st.get("en", "")))
    for s, n, d in T.DEZ: L.append(item("estilos", "dez-" + s, n, d, "Nossos 10 estilos", "teste de estilo em reel", f"Use o estilo {n} da página 10estilos.", SITE / "10estilos", "https://andersonbrito.com/10estilos/", img(SITE / f"10estilos/{s}.jpg", PUB / f"dez-{s}.webp")))
    # lettering
    amo = KIT / "legendas-virais/amostras"; sys.path.insert(0, "/Volumes/ANDY 1TB/anderson_Os/07_automacoes/legendas_virais")
    for s, (n, d, q) in T.LETTERING.items():
        im = PUB / f"let-{s}.webp"
        if (amo / f"{s}.png").exists(): i = img(amo / f"{s}.png", im, recorte=(0, 555, 1080, 1365))
        else:
            def go(s=s, im=im):
                import legendas_virais as lv; q_ = lv.png_destaque("DESTAQUE", s, W=1080, H=1920).crop((0, 555, 1080, 1365)); bg = Image.new("RGBA", q_.size, (222, 222, 218, 255)); bg.alpha_composite(q_); bg = bg.convert("RGB"); bg.thumbnail((480, 480)); bg.save(im, "WEBP", quality=78)
            i = agenda(im, go)
        v = clipe(amo / f"{s}.mp4", PUB / f"let-{s}.mp4", filtro="crop=1080:810:0:555") if (amo / f"{s}.mp4").exists() else ""
        L.append(item("lettering", s, n, d, "Lettering viral", q, f"Use o lettering {s} (legendas_virais) só na palavra ou frase de destaque.", "/Volumes/ANDY 1TB/anderson_Os/07_automacoes/legendas_virais/legendas_virais.py", i=i, v=v))
    # legendas da fala
    sys.path.insert(0, str(Path.home() / ".claude/base/legendas")); import legendas as lg
    amo = KIT / "legendas/amostras"
    for s, e in lg.ESTILOS.items():
        d = re.sub(r"\s*\((REF|AD)[^)]*\)|^(REF )?AD \d+[^:]*:\s*", "", e["desc"]); d = re.sub(r"REF AD \d+[^:]*:\s*", "", d).strip(); d = d[:1].upper() + d[1:].rstrip(".") + "."
        im = PUB / f"leg-{s}.webp"; f = amo / f"{s}.mp4"
        if f.exists(): i = quadro(f, im, 2.2, "crop=800:600:140:1083"); v = clipe(f, PUB / f"leg-{s}.mp4", .5, filtro="crop=800:600:140:1083")
        else:
            def go(s=s, im=im, n=e.get("n", 3)):
                ps = ["olha", "como", "fica", "na", "tela"][:n] if n > 1 else ["exemplo"]; q_ = lg.quadro(s, ps, ativa=min(1, len(ps) - 1)); W, H = 1080, 810
                g = Image.linear_gradient("L").resize((W, H)); bg = Image.composite(Image.new("RGB", (W, H), (38, 58, 66)), Image.new("RGB", (W, H), (112, 96, 88)), g).convert("RGBA"); bg.alpha_composite(q_, (0, (H - q_.height) // 2)); bg = bg.convert("RGB").crop((100, 75, 980, 735)); bg.thumbnail((480, 480)); bg.save(im, "WEBP", quality=78)
            i = agenda(im, go); v = ""
        L.append(item("legendas", s, T.LEGENDAS_NOME.get(s, s), d, "Uma palavra por vez" if e.get("n") == 1 else "Várias palavras", "fala em qualquer vídeo", f"Legende a fala com o estilo {s} do pack ~/.claude/base/legendas.", "~/.claude/base/legendas/legendas.py", i=i, v=v, k=s))
    # motion pronto
    for s, (n, d, q) in T.MOTION.items():
        pe = next((x for x in (s, s + "_16x9", s + "_9x16") if (KIT / f"motion/quadros/{x}.png").exists()), None)
        if not pe: falhas.append("motion sem quadro: " + s); continue
        w = KIT / f"motion/webm/{pe}.webm"; c = "transicoes" if s.startswith("transicao") else "efeitos" if s.startswith("loop") or s == "barras-cinema" else "motion"
        L.append(item(c, s, n, d, "Pack próprio", q, f"Use o elemento {s} do pack de motion (webm com fundo transparente).", KIT / "motion/webm", i=quadro(w, PUB / f"mot-{s}.webp", dur(w) * .3) if s in ("transicao-wipe", "transicao-flash") else img(KIT / f"motion/quadros/{pe}.png", PUB / f"mot-{s}.webp", fundo=(118, 130, 134) if s.startswith(("moldura", "barras")) else FUNDO), v=clipe(w, PUB / f"mot-{s}.mp4") if w.exists() else ""))
    # materiais gráficos nossos
    for s, n, d in (("grade", "Grade", "Linhas finas de grade em movimento."), ("gradiente", "Gradiente", "Cor que respira devagar."), ("pontilhado", "Pontilhado", "Pontos que formam uma malha."), ("ruido", "Ruído", "Textura leve de granulado.")):
        L.append(item("graficos", "fundo-" + s, "Fundo " + n.lower(), d, "Fundos próprios", "atrás de texto e tela", f"Use o fundo {s} do pack (parado ou em loop).", KIT / "fundos", i=img(KIT / f"fundos/estaticos/fundo-{s}_16x9.png", PUB / f"fun-{s}.webp"), v=clipe(KIT / f"fundos/loops/fundo-{s}-loop_16x9.mp4", PUB / f"fun-{s}.mp4")))
    L.append(item("graficos", "zona-segura", "Zona segura", "Guia do que o Instagram e o TikTok cobrem na tela. Existe em 9:16, 4:5 e 16:9.", "Guias", "antes de posicionar texto", "Confira o texto com a guia de zona segura.", KIT / "guias", i=img(KIT / "guias/zona-segura-9x16.png", PUB / "gui-zona.webp")))
    ic = [Path(p) for p in espalha(sorted(glob.glob(str(KIT / "icones/png-branco-256/**/*.png"), recursive=True)), 24)]
    def icones(dest=PUB / "ico-lucide.webp"):
        W = Image.new("RGB", (480, 320), FUNDO)
        for i, o in enumerate(ic): im = Image.open(o).convert("RGBA").resize((44, 44)); W.paste(im, (i % 6 * 80 + 18, i // 6 * 80 + 18), im)
        W.save(dest, "WEBP", quality=82)
    L.append(item("graficos", "icones", "Ícones em traço", "298 ícones em SVG por tema (alerta, dinheiro, mídia, pessoas) e 66 em PNG branco. Uso livre.", "Ícones", "lista, número, botão", "Use os ícones Lucide do pack.", KIT / "icones", "https://lucide.dev", agenda(PUB / "ico-lucide.webp", icones)))
    for s, n, d in (("reel-9x16", "Modelo de reel", "Projeto vertical em HTML: roteiro em um arquivo, cena animada e montagem automática."), ("corte-podcast", "Modelo de corte", "Script que recebe os destaques e corta o episódio em vertical."), ("carrossel", "Modelo de carrossel", "Lâminas a partir de um arquivo de texto, com exportação em imagem.")):
        am = next((p for p in sorted((KIT / f"modelos-de-projeto/{s}/saida").rglob("*")) if p.suffix.lower() in (".png", ".jpg", ".mp4") and not p.name.startswith("._")), None)
        am = None if s == "corte-podcast" else am  # a amostra é só um vídeo de teste
        i = "" if not am else quadro(am, PUB / f"mod-{s}.webp") if am.suffix == ".mp4" else img(am, PUB / f"mod-{s}.webp")
        L.append(item("graficos", s, n, d, "Modelos de projeto", "começar rápido", f"Comece pelo modelo {s}.", KIT / f"modelos-de-projeto/{s}", i=i, v=clipe(am, PUB / f"mod-{s}.mp4") if am and am.suffix == ".mp4" else ""))
    # motores (exemplo pode ficar no Mac: prefixo mac:)
    esp = {"@glass": None, "@toon": next(iter(glob.glob(str(REF.parent / "BACKUP FATOS*/noticias/01-reforma-tributaria-toon/*_final.mp4"))), None), "@kairos": next(iter(arqs(MAC.parent / "kairos", (".mp4",))[-1:]), None), "@mazzaropi": next(iter(arqs(MAC.parent / "mazzaropi", (".mp4",))[-1:]), None)}
    for s, n, d, q, u, p, m in T.MOTORES:
        p = {"@kairos-dir": PERS / "kairos/_motor", "@mazzaropi-dir": PERS / "mazzaropi/motor"}.get(p, p); i = v = ""
        o = esp[m] if m.startswith("@") else m.removeprefix("mac:")
        if o and Path(o).exists():
            if str(o).endswith(".jpg"): i = img(o, PUB / f"eng-{s}.webp")
            elif MAC.parent.exists(): MAC.mkdir(exist_ok=True); i = "mac:" + quadro(o, MAC / f"eng-{s}.webp"); v = "mac:" + clipe(o, MAC / f"eng-{s}.mp4", 2, 6, w=300)
        elif o: falhas.append("motor sem amostra: " + s)
        L.append(item("motores", s, n, d, "Motores", q, u + ".", p, i=i, v=v, ex=f"{u}. Tema: "))
    capa = {"legendas-virais": "let-vermelho.webp", "lemo-opuscar": "est-woodcut.webp", "motion-por-referencia": "est-swiss-motion.webp", "remotion-captions": "leg-fantasma.webp", "editar-com-ia": "mod-reel-9x16.webp"}
    for ln in T.SKILLS.strip().splitlines():
        s, g, d, ex = ln.split("|"); L.append(item("skills", s, s, d, g, u=f"Use a skill {s}.", p=f"~/.claude/skills/{s}", i=capa.get(s, ""), ex=ex, st="em uso" if (Path.home() / f".claude/skills/{s}").exists() else "desligada"))
    for ln in T.SKILLS_PLUGIN.strip().splitlines():
        n, g, d, ex, st = ln.split("|"); pl, sk = n.split(":"); L.append(item("skills", slug(sk), sk, d, g, u=f"Use a skill {n}.", ex=ex, st=st, k="Plugin " + pl))
    for ln in T.SKILLS_KIT.strip().splitlines():
        s, g, d, ex = ln.split("|"); L.append(item("skills", s, s, d, g, u=f"Use a skill {s} do kit. Leia o SKILL.md da pasta indicada.", p=KITR / f"skills/{s}", ex=ex, st="no kit", k="Kit Editar com Claude"))
    for ln in T.SKILLS_CATALOGO.strip().splitlines():
        s, g, d, ex, st, p = ln.split("|"); L.append(item("skills", s, s, d, g, u=f"Use a skill {s}.", p=p, ex=ex, st=st))
    for s, n, d, q in T.PECAS:
        L.append(item("graficos", s, n, d, "Pacote gráfico do kit", q, f"Use a peça {s}.png do pacote gráfico do kit.", KITR / f"pacote-grafico/{s}.png", i=img(KITR / f"pacote-grafico/{s}.png", PUB / f"pec-{s}.webp")))
    # prompts das páginas abertas do site
    pg = (SITE / "gratis.html").read_text(); limpa = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
    for a in re.findall(r'<article class="pr[^"]*">(.*?)</article>', pg, re.S):
        n = limpa(re.search(r"<h3>(.*?)</h3>", a, re.S)[1]); L.append(item("prompts", "gratis-" + slug(n), n, "Prompt aberto da página grátis do site.", "Página grátis", u=limpa(re.search(r"<pre[^>]*>(.*?)</pre>", a, re.S)[1]), l="https://andersonbrito.com/gratis.html"))
    pg = (SITE / "chatgpt-capcut.html").read_text()
    for k, (n, d) in enumerate((("ChatGPT edita no CapCut", "O Codex escreve o projeto do CapCut com narração, imagens e tempos."), ("Versão vertical no CapCut", "Segundo pedido, na mesma conversa, para sair em 9:16.")), 1):
        L.append(item("prompts", f"capcut-{k}", n, d, "ChatGPT + CapCut", u=limpa(re.search(rf'<pre id="p{k}">(.*?)</pre>', pg, re.S)[1]), l="https://andersonbrito.com/chatgpt-capcut.html", i=img(SITE / "assets/tutorial-capcut/capa.jpg", PUB / "tut-capcut.webp")))
    L.append(item("kit", "tutorial-capcut", "Tutorial ChatGPT + CapCut", "Passo a passo aberto no site: pasta, projeto modelo, pedido no Codex e revisão no CapCut.", "Páginas do site", "editar no CapCut com ajuda de IA", "Siga o tutorial do site para montar este vídeo no CapCut.", SITE / "chatgpt-capcut.html", "https://andersonbrito.com/chatgpt-capcut.html", PUB.joinpath("tut-capcut.webp").name, clipe(SITE / "assets/tutorial-capcut/exemplo.mp4", PUB / "tut-capcut.mp4", 1, 6)))
    L.append(item("kit", "pagina-gratis", "Página grátis", "Amostra aberta do kit: 10 estilos de animação, 5 prompts e 10 ferramentas.", "Páginas do site", "mandar como isca", "Use a página grátis como material de apoio.", SITE / "gratis.html", "https://andersonbrito.com/gratis.html", img(SITE / "assets/kit-claude/poster2.jpg", PUB / "kit-gratis.webp")))
    for ln in T.PLUGINS.strip().splitlines():
        n, g, d, ex, st = ln.split("|"); L.append(item("plugins", slug(n.replace(" (plugin)", "")), n, d, g, u=f"Use {n}.", ex=ex, st=st))
    for r, n, g, d, ex, st in T.REPOS:
        s = slug(n); f = PUB / f"rep-{s}.webp"
        def og(r=r, f=f):
            tmp = f.with_suffix(".tmp"); subprocess.run(["curl", "-fsSL", "--retry", "3", "--retry-delay", "4", "-m", "40", "-o", str(tmp), f"https://opengraph.githubassets.com/acervo/{r}"], check=True, capture_output=True)
            im = Image.open(tmp).convert("RGB"); im.thumbnail((480, 300)); im.save(f, "WEBP", quality=78); tmp.unlink()
        L.append(item("ferramentas", s, n, d, g, u=f"Use {n} (github.com/{r}).", l=f"https://github.com/{r}", i=agenda(f, og), st=st, ex=ex))
    for n, g, d, ex, st, l in T.SITES: L.append(item("ferramentas", slug(n), n, d, g, u=f"Use {n} ({l}).", l=l, st=st, ex=ex))
    L += aivl()
    return L

def mac():
    MAC.mkdir(parents=True, exist_ok=True); L = []
    for pv in sorted(MAT.rglob("(Preview)")):
        pai = pv.parent; rel = pai.relative_to(MAT); pack = re.sub(r"_for_PP_by_.*|_temp4ur", "", rel.parts[0]).replace("Graphics Pack for Premiere Pro", "Graphics Pack")
        if "Fragments1" in rel.parts[0]: continue  # repetido do Fragments
        vs = arqs(pv, VID)
        if not vs: continue
        ch = re.sub(r"^\d+\.\s*", "", pai.name).lower().strip(); n, d, c = T.PACK.get(ch, (pai.name, "Elementos do pack.", "graficos"))
        if ch not in T.PACK: falhas.append("pack sem texto: " + pai.name)
        c = next((x for k, x in T.PACK_FORCA.items() if pack.startswith(k)), c)
        if len(rel.parts) > 2 and rel.parts[1] in ("Horizontal", "Vertical"): n += " " + rel.parts[1].lower()
        s = slug(f"{pack}-{rel.parts[1] if len(rel.parts) > 2 else ''}-{pai.name}"); am = espalha(vs, 6)
        L.append(item(c, "pk-" + s, n, f"{d} {len(vs)} variações.", pack, "", f"Use {n.lower()} do {pack}. Os .mogrt abrem no Premiere; para outro programa, use como referência do movimento.", pai, i=folha(am, MAC / f"{s}.webp"), v=sequencia(am[:4], MAC / f"{s}.mp4"), st="Premiere", vr=[x.stem.strip("_ ") for x in am]))
    for pk in sorted((MAT / "AtomX").glob("PACK*")):
        for d_ in sorted(p for p in (pk / "Atom Preview Assets").glob("*") if p.is_dir()):
            nome = d_.name; n, c = (T.ATOM[nome], "transicoes") if nome in T.ATOM else T.ATOM2.get(nome, (None, None))
            if not n: continue
            vs = sorted(p for p in d_.rglob("*") if p.suffix.lower() in (".gif", ".mp4", ".png", ".jpg") and not p.name.startswith("._"))
            if not vs: continue
            pn = re.sub(r"^PACK\s*-\s*", "", pk.name); s = slug(f"atomx-{pn}-{nome}"); am = espalha(vs, 6); mv = [x for x in espalha([x for x in vs if x.suffix.lower() in (".gif", ".mp4")], 4)]
            L.append(item(c, "pk-" + s, n, f"Coleção {pn} do AtomX. {len(vs)} variações.", "AtomX", "", f"Use {n.lower()} do AtomX ({pn}) no Premiere.", pk, i=folha(am, MAC / f"{s}.webp"), v=sequencia(mv, MAC / f"{s}.mp4") if mv else "", st="Premiere", vr=[x.stem for x in am]))
    lm = MAT / "Legendas Master V3.0/Legendas Master/templates"
    for d_ in sorted(p for a in lm.glob("*") if a.is_dir() for p in a.glob("*") if p.is_dir()):
        vs = sorted(p for p in d_.rglob("*.mp4") if not p.name.startswith("._"))
        if vs: s = slug(f"legendas-master-{d_.parent.name}-{d_.name}"); am = espalha(vs, 6); L.append(item("titulos", "pk-" + s, f"{d_.parent.name}, {d_.name}", f"Composição de texto do Legendas Master. {len(vs)} variações. Serve de referência de lettering.", "Legendas Master", "", f"Use como referência o texto {d_.parent.name}, {d_.name}, do Legendas Master.", d_, i=folha(am, MAC / f"{s}.webp"), v=sequencia(am[:4], MAC / f"{s}.mp4"), st="Premiere", vr=[x.stem for x in am]))
    # clipes soltos de vídeo (camada por cima ou fundo)
    for nome, d_, n, d, c in (("lensfx", MAT / "CinePacks FREE Lens FX", "Luz de lente", "Reflexos reais de lente para pôr por cima em modo Tela.", "efeitos"), ("whip", PEN / "SAMPLE Analog Whip FX", "Chicote analógico", "Passagem de câmera rápida filmada em película.", "transicoes"), ("fundos-pen", PEN / "Backgrounds Animados", "Fundos animados", "Fundos em vídeo para texto e palco.", "graficos"), ("bg-pen", PEN / "BG", "Grades e papéis", "Grade, papel e mapa topográfico em 4K.", "graficos"), ("efeitos-pen", PEN / "efeitos ", "Partículas e rede digital", "Fundos de tecnologia com pontos e linhas.", "efeitos"),
                              ("frames", PEN / "Meu pack/Frames Film Antigo-20250625T173535Z-1-001", "Molduras de filme", "Bordas de película antiga.", "efeitos"), ("grao", PEN / "Meu pack/Grain_Estilizar_Vídeo", "Grão e textura", "Película 8, 16 e 35 mm, fita e rabisco.", "efeitos"), ("jornal", PEN / "Meu pack/Papel_Jornal_Transicao", "Papel e jornal", "Folha e jornal cobrindo a cena.", "transicoes"), ("fog", PEN / "Meu pack/Particulas e Fog PRO", "Partículas e neblina", "Poeira e fumaça filmadas para dar profundidade.", "efeitos")):
        vs = sorted(p for p in d_.rglob("*") if p.suffix.lower() in (".mp4", ".mov") and not p.name.startswith("._")) if d_.exists() else []
        if not vs: falhas.append("pasta sem vídeo: " + nome); continue
        am = espalha(vs, 6); L.append(item(c, nome, n, f"{d} {len(vs)} arquivos.", "Pen drive" if str(d_).startswith(str(PEN)) else "CinePacks", "", f"Use {n.lower()} da pasta indicada.", d_, i=folha(am, MAC / f"{nome}.webp"), v=sequencia(am[:4], MAC / f"{nome}.mp4"), vr=[x.stem[:50] for x in am]))
    gr = arqs(PEN / "BG/Gradients", (".png",)); 
    if gr: L.append(item("graficos", "gradientes-pen", "Gradientes parados", f"{len(gr)} gradientes em imagem.", "Pen drive", "", "Use um gradiente da pasta indicada.", PEN / "BG/Gradients", i=folha(espalha(gr, 6), MAC / "gradientes-pen.webp")))
    # sons
    for base, g, pre in ((PEN / "SFX BIBLIOTECA", "Efeitos sonoros", "sfx"), (PEN / "TRILHAS", "Trilhas", "tri")):
        for d_ in sorted(p for p in base.glob("*") if p.is_dir() and not p.name.startswith("_")) if base.exists() else []:
            fs = [p for p in sorted(d_.rglob("*")) if p.suffix.lower() in AUD and not p.name.startswith("._") and not re.search(r"errado|advert", p.name, re.I)]
            if not fs: continue
            s = slug(d_.name); am = espalha(fs, 8 if pre == "sfx" else 5); ss = [dict(n=re.sub(r"[_\s]+", " ", unquote(x.stem)).strip()[:60], f=som(x, MAC / f"{pre}-{s}-{k}.mp3", 0 if pre == "sfx" else 20, 5 if pre == "sfx" else 12)) for k, x in enumerate(am)]
            tx, q = T.SFX.get(d_.name, ("trilhas deste clima", "")) if pre == "sfx" else (f"Trilhas da pasta {d_.name}", "conferir direito de uso antes de anúncio" if s not in ("suno-ia", "magnific-ia") else "feitas por nós com IA")
            L.append(item("sons", f"{pre}-{s}", d_.name, f"{tx[:1].upper() + tx[1:]}. {len(fs)} arquivos.", g, q, f"Use sons da pasta {d_.name}.", d_, s=ss))
    # kit pago: fica só no Mac
    D = dados_kit(); tipos = {t["id"]: t for t in D["TIPOS"]}
    for p in D["PROMPTS"]:
        t = tipos.get(p["tipo"], {}); e = (p.get("exemplo") or t.get("exemplo") or "").lstrip("/"); f = SITE / e if e else None; i = v = ""
        if f and f.suffix == ".mp4" and f.exists(): i, v = quadro(f, MAC / f"kit-{f.stem}.webp"), clipe(f, MAC / f"kit-{f.stem}.mp4", 1, 7, w=300)
        L.append(item("prompts", p["id"], p["titulo"], p["quando_usar"], t.get("nome", p["tipo"]), u=p["prompt"], r=p.get("resultado", ""), cr=p.get("correcao", ""), i=i, v=v))
    aula = ECC / "editar-com-claude_vsl_v1.mp4"; lk = dict(re.findall(r'^\s*(\w+):\s*"([^"]+)"', (SITE / "acesso/links.js").read_text(), re.M))
    L.append(item("kit", "aula", "Aula em vídeo", "A aula do site que mostra como editar com o Claude, do bruto ao vídeo pronto.", "Aula e leitura", "relembrar o método ou tirar trecho para post", "Assista a esta aula com a skill watch e siga o mesmo método.", aula, f"https://youtu.be/{lk['aula_youtube']}", quadro(aula, MAC / "kit-aula.webp", 20), clipe(aula, MAC / "kit-aula.mp4", 15, 8)))
    def pdf(orig, dest):
        def go():
            import pymupdf
            x = pymupdf.open(orig)[0].get_pixmap(dpi=90); im = Image.frombytes("RGB", (x.width, x.height), x.samples); im.thumbnail((480, 640)); im.save(dest, "WEBP", quality=78)
        return agenda(dest, go)
    for s, n, d, a, k in (("ebook", "E-book Editar com Claude", "O livro do kit, com as aulas práticas do primeiro vídeo ao motion em código.", "Editar com Claude - e-book.pdf", "ebook"), ("manual-rapido", "Manual rápido", "Resumo para começar hoje: o que instalar, a pasta e o primeiro pedido.", "Manual rapido - Editar com Claude.pdf", "manual_rapido")):
        L.append(item("kit", s, n, d, "Aula e leitura", "consultar o método", f"Leia {n} e use o método neste vídeo.", KITR / a, lk.get(k, ""), pdf(KITR / a, MAC / f"kit-{s}.webp")))
    L.append(item("kit", "catalogo-de-skills", "Catálogo de skills", "66 skills por categoria: o que cada uma faz, quando usar e de onde vem.", "Aula e leitura", "escolher a skill certa", "Consulte o catálogo e diga qual skill serve para este vídeo.", KITR / "skills-catalogo/CATALOGO-DE-SKILLS.md", lk.get("catalogo_skills", "")))
    L.append(item("kit", "pacote-de-edicao", "Pacote de Edição", "Letterings, legendas, ícones, motion, fundos, guias e projetos prontos. Cada peça também aparece na categoria dela.", "Pacotes", "levar o conjunto inteiro para uma sessão", "Use as peças do Pacote de Edição.", KIT, lk.get("pacote_edicao_zip", "")))
    for a, n, d, u in T.MODELOS: L.append(item("kit", "modelo-" + slug(a), n, d, "Modelos de arquivo", "começar um projeto novo", u, KITR / f"modelos/{a}", lk.get("modelos_zip", "")))
    for pk, n, k in (("pack-impacto", "Pack Impacto", "pack_impacto_zip"), ("pack-estudio", "Pack Estúdio", "pack_estudio_zip")):
        base = ECC / "packs" / pk; por = {}
        for r in csv.DictReader(open(base / "indice.csv", encoding="utf-8-sig")): por.setdefault(r["categoria"], []).append(base / r["arquivo"])
        tr = {c: x for c, x in por.items() if c.startswith("Trilha")}; ef = {c: x for c, x in por.items() if c not in tr}; ne, nt = sum(map(len, ef.values())), sum(map(len, tr.values()))
        def toca(fs, pre): return [dict(n=re.sub(r"[_\s]+", " ", x.stem)[:60], f=som(x, MAC / f"{pre}-{j}.mp3", 20 if "trilha" in str(x.relative_to(base)) else 0, 12 if "trilha" in str(x.relative_to(base)) else 5)) for j, x in enumerate(fs)]
        L.append(item("kit", pk, n, f"{ne} efeitos sonoros em WAV" + (f" e {nt} trilhas sem voz. Já inclui o Pack Impacto." if nt else ", separados por categoria."), "Pacotes", "som em qualquer vídeo", f"Use sons do {n}. Escolha pelo indice.csv da pasta.", base, lk.get(k, ""), s=toca([x[0] for x in por.values()][:8], f"kit-{pk}")))
        if pk == "pack-estudio":
            for c, fs in por.items(): L.append(item("sons", "est-" + slug(c), c, f"{len(fs)} {'arquivo' if len(fs) == 1 else 'arquivos'} do Pack Estúdio, em WAV.", "Pack Estúdio", "", f"Use sons de {c} do Pack Estúdio.", fs[0].parent, s=toca(espalha(fs, 6), f"est-{slug(c)}")))
    # referências de terceiros
    for f in sorted(p for p in REF.glob("*.mp4") if not p.name.startswith("._")):
        t = next((v for k, v in T.REFS.items() if f.name.startswith(k)), None)
        if not t: falhas.append("referência sem texto: " + f.name); continue
        s = slug(f.stem)[:50]; L.append(item("referencias", s, *t, "Motion e design", "estudar a técnica", "Estude esta referência quadro a quadro com a skill motion-por-referencia. Copie a técnica, nunca o visual.", f, i=quadro(f, MAC / f"ref-{s}.webp"), v=clipe(f, MAC / f"ref-{s}.mp4", 1, 7, w=300)))
    for f in sorted(p for d_ in (GAR, REF / "garimpo-2026-11-06") if d_.exists() for p in d_.rglob("*.mp4") if not p.name.startswith("._")):
        cod = f.stem if f.parent.parent == GAR else re.sub(r"^.*_(D\w{10})$", r"\1", f.stem); cod = next((k for k in T.GARIMPO if f.stem.endswith(k)), cod); t = T.GARIMPO.get(cod)
        if not t: falhas.append("garimpo sem texto: " + f.name); continue
        s = slug(cod); L.append(item("referencias", "g-" + s, *t, "Ideias de reel", "adaptar a ideia ao nosso tema", "Adapte a ideia desta referência com roteiro e visual próprios.", f, f"https://www.instagram.com/reel/{cod}/", quadro(f, MAC / f"gar-{s}.webp"), clipe(f, MAC / f"gar-{s}.mp4", 0, 7, w=300)))
    for d_ in sorted(REF.glob("pinterest*")):
        fs = arqs(d_, (".jpg", ".jpeg", ".png", ".webp")); n = {"pinterest-fato-indigesto": "Mural Fato Indigesto", "pinterest-fi-cinema": "Mural cinema", "pinterest-fi-colagem": "Mural colagem", "pinterest-fi-modelo2": "Mural modelo 2", "pinterest-fi-suico": "Mural suíço"}.get(d_.name, d_.name)
        if fs: L.append(item("referencias", d_.name, n, f"{len(fs)} imagens salvas do Pinterest.", "Murais", "definir paleta e composição", "Use este mural só como direção visual.", d_, i=folha(fs[:6], MAC / f"{d_.name}.webp", cel=(160, 200))))
    # personagens
    cs = PEN / "CHARACTER SHEET ANDERSON"
    for s, n, d, f in (("anderson", "Anderson", "Ficha mais recente. Sempre com óculos.", cs / "sheet mr anderson novembro 2026.png"), ("anderson-outubro", "Anderson, outubro", "Ficha anterior, para comparar.", cs / "sheet anderson outubro 2026.png"), ("neo", "Anderson como Neo", "Versão cinema, casaco preto.", cs / "sheet neo novembro 2026.png"), ("tommy", "Anderson em Vice City", "Versão anos 80 com camisa florida.", cs / "sheet tommy vercetti novembro 2026.png"), ("tony", "Anderson de terno anos 80", "Versão filme de máfia.", cs / "sheet tony montana novembro 2026.png"),
                       ("narah", "Índia Narah", "Apresentadora do TikTok Shop. Sempre com fala.", Path("/Volumes/ANDY 1TB/TIK TOK/INDIA NARAH/india sheet.jpeg")), ("kairos", "Kairos", "Personagem de fé e música. Voz só nas músicas.", PERS / "kairos/00_identidade/kairos-character-sheet-significado.jpg"), ("mazzaropi", "Mazzaropi", "Só as camisas cinza e branca da ficha oficial.", PERS / "mazzaropi/base-oficial/character-sheet-oficial.jpg"), ("seufofudo", "Seu Fofudo", "Ficha do personagem ruivo.", PERS / "seufofudo/00_identidade/fofudo-sheet-ruivo.png")):
        if not f.exists(): falhas.append("ficha não encontrada: " + n); continue
        L.append(item("personagens", s, n, d, "Você" if s.startswith(("anderson", "neo", "tommy", "tony")) else "Perfis", "manter o rosto igual", f"Anexe a ficha de {n} antes de gerar.", f, i=img(f, MAC / f"per-{s}.webp", 640)))
    return L

def main():
    q = sys.argv[1] if len(sys.argv) > 1 else "tudo"; hoje = datetime.date.today().isoformat(); saidas = []
    if q in ("tudo", "publico"): saidas.append((PUB / "publico.json", dict(em=hoje, cats=[dict(id=a, n=b, d=c) for a, b, c in T.CATS], combos=[dict(n=a, d=b, ids=c, pedido=d) for a, b, c, d in T.COMBOS], itens=publico())))
    if q in ("tudo", "mac"):
        if not MAC.parent.exists(): sys.exit("O ANDY não está conectado.")
        saidas.append((MAC / "privado.json", dict(em=hoje, itens=mac())))
    print(f"{len(tarefas)} exemplos para gerar", flush=True); ruins = set()
    def roda(t):
        try: t[1]()
        except Exception as e: ruins.add(t[0].name); falhas.append(f"{t[0].name}: {str(e)[:120]}")
    with ThreadPoolExecutor(5) as ex: list(ex.map(roda, tarefas))
    for f, d in saidas:
        for it in d["itens"]:
            for k in ("i", "v"):
                if it.get(k, "").removeprefix("mac:") in ruins: it.pop(k)
            if "s" in it: it["s"] = [x for x in it["s"] if x["f"] not in ruins]
        ids = [x["id"] for x in d["itens"]]; rep = {x for x in ids if ids.count(x) > 1}
        if rep: falhas.append(f"id repetido: {rep}")
        f.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":"))); print(f.name, len(d["itens"]), "itens")
    print("\n".join(["Falhas:"] + falhas) if falhas else "Sem falhas.")

if __name__ == "__main__": main()
