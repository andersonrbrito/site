#!/usr/bin/env python3
"""MineR_ em modo feed: baixa o vídeo de cada link garimpado (yt-dlp) e guarda no espelho do ANDY (não usa o Storage do Supabase).
Arquivos em aprovacoes/miner/: <id>.mp4, <id>.txt (copy do post original) e <id>.jpg (thumb, tirada do vídeo ou da capa salva no link).
O painel acha os arquivos pelo id do link, sem coluna nova no banco.

Uso:  python3 tools/miner_baixar.py [limite]      (padrão: 30 links por vez, os mais novos primeiro, só os que ainda não têm vídeo)
"""
import base64, json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from agente import ESPELHO, call, guardar

LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 30
PASTA = os.path.join(ESPELHO, "aprovacoes/miner")
if not os.path.isdir(ESPELHO): raise SystemExit("O HD ANDY não está montado.")
os.makedirs(PASTA, exist_ok=True)
tem = lambda l, ext: os.path.exists(os.path.join(PASTA, l["id"] + ext))

r = call("agente", {"op": "select", "table": "miner_links", "select": "id,url,platform,saved_at,thumbnail_url", "is_null": ["archived_at"], "order": "saved_at", "limit": 1000})
if "data" not in r: raise SystemExit(json.dumps(r))
todos = sorted(r["data"], key=lambda l: l["saved_at"], reverse=True)

def thumb(l):
    """Thumb leve (360 px): frame de 1 s do vídeo; sem vídeo, a capa em data URL do link."""
    if tem(l, ".jpg"): return
    with tempfile.TemporaryDirectory() as d:
        jpg = os.path.join(d, l["id"] + ".jpg")
        if tem(l, ".mp4"):
            for t in ("1", "0"):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", os.path.join(PASTA, l["id"] + ".mp4"), "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "5", jpg], capture_output=True, timeout=60)
                if os.path.exists(jpg) and os.path.getsize(jpg): break
        elif (l["thumbnail_url"] or "").startswith("data:image/") and "," in l["thumbnail_url"]:
            open(jpg, "wb").write(base64.b64decode(l["thumbnail_url"].split(",", 1)[1]))
        if os.path.exists(jpg) and os.path.getsize(jpg): guardar(jpg, "miner")

def baixar(l):
    with tempfile.TemporaryDirectory() as d:
        mp4 = os.path.join(d, f"{l['id']}.mp4")
        cmd = ["yt-dlp", "-q", "--no-warnings", "--no-playlist", "--playlist-items", "1", "-f", "b[ext=mp4][height<=720]/bv*[height<=720]+ba/b",
               "--merge-output-format", "mp4", "--write-info-json", "-o", mp4, l["url"]]
        try: p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired: print("  falhou:", l["url"], "tempo esgotado", flush=True); return False
        if p.returncode or not os.path.exists(mp4):
            print("  falhou:", l["url"], (p.stderr or "").strip()[-160:], flush=True); return False
        info = {}
        for f in os.listdir(d):
            if f.endswith(".info.json"): info = json.load(open(os.path.join(d, f)))
        txt = os.path.join(d, f"{l['id']}.txt")
        open(txt, "w").write((info.get("description") or info.get("title") or "").strip())
        guardar(txt, "miner"); guardar(mp4, "miner")
        print("  ok:", l["url"], flush=True); return True

links = [l for l in todos if not tem(l, ".mp4") and l["platform"] in ("instagram", "tiktok", "x", "youtube")][:LIM]
print(f"{len(links)} links para baixar", flush=True)
with ThreadPoolExecutor(3) as ex:
    res = list(ex.map(baixar, links))
    list(ex.map(thumb, todos))
# o painel publicado lê esta lista pelo túnel
json.dump(sorted(f for f in os.listdir(PASTA) if not f.startswith(".") and f != "lista.json"), open(os.path.join(PASTA, "lista.json"), "w"))
print(json.dumps({"baixados": sum(res), "falhas": len(res) - sum(res), "thumbs": sum(tem(l, ".jpg") for l in todos), "links": len(todos)}))
