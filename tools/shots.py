"""Tira fotos de uma página do preview. Uso: python3 tools/shots.py <slug|home> <largura> [fatia=1300] [rotulo]"""
import subprocess, sys, re, pathlib
from PIL import Image
root = pathlib.Path(__file__).resolve().parent.parent
slug, w = sys.argv[1], int(sys.argv[2])
step = int(sys.argv[3]) if len(sys.argv) > 3 else 1300
label = sys.argv[4] if len(sys.argv) > 4 else f"{slug}-{w}"
page = root/"preview"/("index.html" if slug == "home" else f"{slug}/index.html")
src = page.read_text(encoding="utf-8")
tmp = page.parent/"_m.html"
def chrome(args, f):
    return subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars",
        "--virtual-time-budget=4000", *args, f"file://{f}"], capture_output=True, text=True, timeout=180)
meas = src.replace("</body>", "<script>addEventListener('load',function(){setTimeout(function(){document.title='H='+document.documentElement.scrollHeight},400)})</script></body>")
tmp.write_text(meas, encoding="utf-8")
out = chrome([f"--window-size={w},900","--dump-dom"], tmp).stdout
H = int(re.search(r"<title>H=(\d+)</title>", out).group(1))
tmp.write_text(src, encoding="utf-8")
png = root/"shots4"/f"{label}.png"
chrome([f"--window-size={w},{min(H,16000)}", f"--screenshot={png}"], tmp)
tmp.unlink()
im = Image.open(png); print(label, "altura", H, im.size)
y = i = 0
while y < im.size[1]:
    im.crop((0, y, w, min(im.size[1], y+step))).save(root/"shots4"/f"{label}_{i:02d}.png"); y += step; i += 1
print("fatias", i)
