#!/usr/bin/env python3
"""Acesso das rotinas do Claude ao banco do painel, sem navegador.
A chave fica em ~/.config/anderson-os/agent.key (fora do Git, só este Mac).

Exemplos:
  agente.py select post_requests '{"eq":{"status":"aberto"},"is_null":["archived_at"]}'
  agente.py insert posts '[{"network":"x","title":"...","body":"...","notes":"..."}]'
  agente.py upsert social_stats '[{"day":"2026-10-21","platform":"x","followers":600,"data":{}}]'
  agente.py update post_requests '{"id":"...","version":3,"rows":{"status":"feito","result_note":"3 rascunhos"}}'
  agente.py meta ig_insights      (números do Instagram pela API oficial, via função "meta")
  agente.py enviar kairos /Volumes/.../versiculo_01.mp4 '{"titulo":"Versículo 1","legenda":"...","tipo":"reel","ferramentas":"Python + Kling 2.5 Unlimited","creditos":0}' [--capa capa.jpg] [--extra lamina2.png ...]
      JSON também aceita "sugestao_em" (ex.: "2026-11-07T18:30:00-03:00") e "sugestao_nota" (por que esse horário).
  agente.py update aprovacoes '{"id":"...","version":N,"rows":{"sugestao_em":"2026-11-07T18:30:00-03:00","sugestao_nota":"pico após as 18h"}}'
      (só muda a sugestão de uma peça já enviada, sem mexer no status)
  agente.py update aprovacoes '{"id":"...","version":N,"rows":{"arquivar":true}}'
      (tira da fila uma peça SUA que ainda está pendente, ex.: versão B que virou --extra do card A; peça já decidida não arquiva)
      (envia para AprovaçõeS_ no painel: copia o arquivo para o espelho no ANDY (sem Storage; APROV_NUVEM=1 força o Storage) e cria/atualiza a linha; reenviar o mesmo arquivo volta para "pendente")
Saída: JSON no stdout."""
import json, os, sys, urllib.request

BASE = "https://lotdkxouotewqyiztdcd.supabase.co/functions/v1/"
KEY = open(os.path.expanduser("~/.config/anderson-os/agent.key")).read().strip()

def call(fn, body):
    # curl usa os certificados do macOS (o Python do python.org não vem com eles configurados)
    import subprocess
    url = BASE + ("meta?action=agente" if fn == "agente" else fn)
    r = subprocess.run(["curl", "-s", "-X", "POST", url, "-H", "Content-Type: application/json", "-H", f"x-agent-key: {KEY}",
                        "--data-binary", "@-", "-m", "300"], input=json.dumps(body), capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except ValueError: return {"error": r.stdout[:300] or r.stderr[:300]}

ESPELHO = "/Volumes/ANDY 1TB/BANCO DE MIDIA"

def guardar(local, perfil):
    """AprovaçõeS_ local: copia para o espelho no ANDY (o painel local em localhost:8090 serve daí) e não usa o Storage.
    Sem o ANDY montado, cai no Storage como antes."""
    import re, shutil
    if os.environ.get("APROV_NUVEM") == "1" or not os.path.isdir(ESPELHO): return subir(local, perfil)
    nome = re.sub(r"[^\w.-]+", "_", os.path.basename(local))[:160]
    path = f"aprovacoes/{perfil}/{nome}"
    dest = os.path.join(ESPELHO, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.abspath(local) != os.path.abspath(dest): shutil.copyfile(local, dest)
    return path

def subir(local, perfil):
    """Sobe um arquivo para aprovacoes/<perfil>/<nome> no Storage privado e devolve o caminho."""
    import mimetypes, re, subprocess
    nome = re.sub(r"[^\w.-]+", "_", os.path.basename(local))[:160]
    path = f"aprovacoes/{perfil}/{nome}"
    r = call("agente", {"op": "upload_url", "path": path})
    if "signedUrl" not in r: raise SystemExit(json.dumps({"error": r.get("error", "sem URL de upload"), "arquivo": local}))
    mime = mimetypes.guess_type(local)[0] or "application/octet-stream"
    up = subprocess.run(["curl", "-s", "-X", "PUT", r["signedUrl"], "-H", f"Content-Type: {mime}", "-H", "x-upsert: true",
                         "--data-binary", f"@{local}", "-m", "900"], capture_output=True, text=True)
    if '"error"' in up.stdout or up.returncode: raise SystemExit(json.dumps({"error": up.stdout[:300] or up.stderr[:300], "arquivo": local}))
    return path

if __name__ == "__main__":
    if sys.argv[1] == "midia_post":  # imagem/capa do PostadoR_: devolve o item pronto para o campo media do post
        import mimetypes
        arq = sys.argv[2]
        print(json.dumps({"path": subir(arq, "postador"), "bucket": "anderson-os-arquivos", "mime": mimetypes.guess_type(arq)[0] or "image/jpeg",
                          "name": os.path.basename(arq), "size": os.path.getsize(arq)}))
        sys.exit(0)
    if sys.argv[1] == "enviar":
        perfil, arquivo, meta = sys.argv[2], sys.argv[3], json.loads(sys.argv[4])
        rest = sys.argv[5:]; capa = None; extras = []
        i = 0
        while i < len(rest):
            if rest[i] == "--capa": capa = rest[i + 1]; i += 2
            elif rest[i] == "--extra": extras.append(rest[i + 1]); i += 2
            else: i += 1
        row = {"arquivo": guardar(arquivo, perfil), "perfil": perfil, "tipo": meta.get("tipo", "reel"), "titulo": meta["titulo"],
               "legenda": meta.get("legenda"), "local_path": meta.get("local_path", os.path.abspath(arquivo)),
               "ferramentas": meta.get("ferramentas"), "creditos": int(meta.get("creditos", 0)),
               "capa": guardar(capa, perfil) if capa else None, "extras": [guardar(x, perfil) for x in extras]}
        for k in ("sugestao_em", "sugestao_nota"):  # só manda quando vier (funciona antes e depois da migration 0035)
            if meta.get(k): row[k] = meta[k]
        print(json.dumps(call("agente", {"op": "upsert", "table": "aprovacoes", "rows": [row]}), ensure_ascii=True))
        sys.exit(0)
    op, arg = sys.argv[1], sys.argv[2]
    extra = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
    if op == "meta": out = call("meta?action=" + arg, {})
    elif op in ("insert", "upsert"): out = call("agente", {"op": op, "table": arg, "rows": extra})
    elif op == "update": out = call("agente", {"op": "update", "table": arg, **extra})
    else: out = call("agente", {"op": "select", "table": arg, **extra})
    print(json.dumps(out, ensure_ascii=True, indent=1))
