import subprocess, re, pathlib, json
root = pathlib.Path(__file__).resolve().parent.parent / "preview"
def run(slug, test, w=1280):
    page = root/("index.html" if slug == "home" else f"{slug}/index.html")
    s = page.read_text(encoding="utf-8")
    s = s.replace("<head>", "<head><script>window.__e=[];addEventListener('error',function(e){__e.push(e.message)})</script>", 1)
    s = s.replace("</body>", "<script>addEventListener('load',function(){setTimeout(function(){try{var r=(function(){"+test+"})();document.title='R='+JSON.stringify({r:r,e:__e})}catch(x){document.title='R='+JSON.stringify({x:String(x),e:__e})}},500)})</script></body>")
    tmp = page.parent/"_t.html"; tmp.write_text(s, encoding="utf-8")
    out = subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu",f"--window-size={w},900","--virtual-time-budget=4000","--dump-dom",f"file://{tmp}"],capture_output=True,text=True,timeout=120).stdout
    tmp.unlink()
    m = re.search(r"<title>R=(.*?)</title>", out, re.S)
    return json.loads(__import__("html").unescape(m.group(1))) if m else out[:200]

T = {}
T["home"] = """
 var before=document.querySelector('[data-f="total"]').textContent;
 var r=document.querySelector('input[name="atv"][value="servicos"]'); r.checked=true; r.dispatchEvent(new Event('change',{bubbles:true}));
 var y=document.querySelector('input[name="ano"][value="2027"]'); y.checked=true; y.dispatchEvent(new Event('change',{bubbles:true}));
 var btn=document.querySelector('.sub-btn'); btn.click();
 return {before:before, after:document.querySelector('[data-f="total"]').textContent, subOpen:document.querySelector('.has-sub').classList.contains('open'), expanded:btn.getAttribute('aria-expanded')};
"""
T["como-abrir-mei"] = """
 var b=[].slice.call(document.querySelectorAll('#checker input[type=checkbox]')); b.forEach(function(x){x.checked=true;x.dispatchEvent(new Event('change',{bubbles:true}))});
 return {n:b.length, verdict:document.getElementById('verdict').textContent.slice(0,40)};
"""
T["limite-de-faturamento-mei"] = "return {calc:document.getElementById('calc-out').textContent.slice(0,90), opts:document.getElementById('calc-mes').options.length};"
T["prazos-do-mei"] = """
 return {minis:document.querySelectorAll('.mini').length, listHidden:document.getElementById('prazos-lista').hidden, agenda:document.querySelectorAll('.agenda .ev').length, aviso:document.querySelectorAll('.cal-aviso').length};
"""
T["ajuda-do-governo-para-mei"] = """
 var tabs=[].slice.call(document.querySelectorAll('.tabs [role=tab]')); tabs[1].click();
 return {tabs:tabs.length, count:document.getElementById('gov-count').textContent, hiddenOnes:document.querySelectorAll('#gov-panel [hidden]').length};
"""
T["golpes-mei"] = "return {sub: typeof document.querySelector('.sub-btn')};"
T["duvidas"] = "return {det:document.querySelectorAll('details').length};"
T["mei-e-clt"] = "return {h1:document.querySelectorAll('h1').length, toc:document.querySelectorAll('.toc a').length};"
if __name__ == "__main__":
    import sys
    for k, t in T.items():
        print(k, run(k, t))
