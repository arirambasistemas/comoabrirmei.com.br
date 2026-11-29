"""Foto com uma ação antes. Uso: mshot.py slug largura altura rotulo 'js'"""
import subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
slug, w, h, label, js = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
page = root/"preview"/("index.html" if slug == "home" else f"{slug}/index.html")
s = page.read_text(encoding="utf-8").replace("</body>", f"<script>addEventListener('load',function(){{setTimeout(function(){{{js}}},200)}})</script></body>")
tmp = page.parent/"_s.html"; tmp.write_text(s, encoding="utf-8")
subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={w},{h}","--virtual-time-budget=3000",f"--screenshot={root}/shots4/{label}.png",f"file://{tmp}"],capture_output=True,timeout=120)
tmp.unlink(); print(label)
