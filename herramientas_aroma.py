import os, shutil, subprocess, textwrap
from google.colab import files, userdata

def ver(texto):
    for ln in str(texto).splitlines():
        print("\n".join(textwrap.wrap(ln, 70)) if ln.strip() else "")

def _url_repo():
    S = chr(47)
    tok = next((userdata.get(k).strip() for k in ["GITHUB_TOKEN", "GH_TOKEN", "TOKEN_GITHUB", "GIT_TOKEN"] if userdata.get(k)), "")
    return f"https:{S}{S}{tok}@github.com{S}distribuidoramacr{S}Aroma-Parfums.git" if tok else f"https:{S}{S}github.com{S}distribuidoramacr{S}Aroma-Parfums.git"

def cargar_desde_github():
    S = chr(47)
    env_g = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    rdir = S + "content" + S + "repo_sync"
    if os.path.exists(rdir): shutil.rmtree(rdir)
    subprocess.run(["git", "clone", "--depth", "1", _url_repo(), rdir], capture_output=True, text=True, env=env_g, timeout=30)
    for fn in os.listdir(rdir):
        if not fn.startswith(".") and os.path.isfile(rdir + S + fn):
            shutil.copy2(rdir + S + fn, S + "content" + S + fn)
    ver("SINCRONIZADO DESDE GITHUB -> /content/ listo sin subir archivos desde PC.")

def leer_protocolo_y_seguirlo_al_pie_de_la_letra_prohibido_saltarse_reglas():
    S = chr(47)
    p = S + "content" + S + "respaldo_protocolo_aroma_REFRESH.txt"
    if os.path.exists(p):
        lns = open(p, encoding="utf-8", errors="ignore").read().splitlines()
        for ln in lns:
            if ln.strip().startswith(("===", "REGLA #0", "1.", "2.", "3.", "4.", "18.", "22.", "35.", "36.", "48.", "50.", "55.", "56.", "57.", "58.", "65.", "68.", "70.", "71.", "72.", "73.", "74.", "75.", "76.", "77.", "78.", "79.", "81.")):
                ver(ln)

def subir_todo(msg, descargar=True):
    S = chr(47)
    env_g = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    rdir = S + "content" + S + "repo_push"
    if os.path.exists(rdir): shutil.rmtree(rdir)
    subprocess.run(["git", "clone", "--depth", "1", _url_repo(), rdir], capture_output=True, text=True, env=env_g, timeout=30)
    archivos = ["index.html", "datos.js", "motor_sincronizacion.py", "respaldo_protocolo_aroma_REFRESH.txt", "herramientas_aroma.py"]
    for fn in archivos:
        if os.path.exists(S + "content" + S + fn): shutil.copy2(S + "content" + S + fn, rdir + S + fn)
    subprocess.run(["git", "-C", rdir, "config", "user.email", "distribuidoramacr@gmail.com"], env=env_g)
    subprocess.run(["git", "-C", rdir, "config", "user.name", "distribuidoramacr"], env=env_g)
    subprocess.run(["git", "-C", rdir, "add"] + [f for f in archivos if os.path.exists(rdir + S + f)], env=env_g)
    cm = subprocess.run(["git", "-C", rdir, "commit", "-m", msg], capture_output=True, text=True, env=env_g)
    ps = subprocess.run(["git", "-C", rdir, "push", "origin", "main"], capture_output=True, text=True, env=env_g, timeout=30)
    ver(f"COMMIT: {cm.stdout.strip()} | PUSH EXIT CODE: {ps.returncode} {ps.stderr.strip()}")
    if descargar: files.download(S + "content" + S + "index.html")
