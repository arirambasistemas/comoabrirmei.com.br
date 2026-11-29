import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from jstest import run
from pages import PAGES
JS = """
 var vw=document.documentElement.clientWidth, bad=[];
 document.querySelectorAll('body *').forEach(function(el){
   var r=el.getBoundingClientRect();
   if(r.width>0 && (r.right>vw+1 || r.left<-1)){
     var cs=getComputedStyle(el); var p=el.parentElement, clip=false;
     while(p&&p!==document.body){var o=getComputedStyle(p).overflowX; if(o==='auto'||o==='hidden'||o==='scroll'){clip=true;break} p=p.parentElement}
     if(!clip && cs.position!=='fixed') bad.push(el.tagName+'.'+(el.className||'')+' '+Math.round(r.left)+'-'+Math.round(r.right));
   }});
 return {sw:document.documentElement.scrollWidth, vw:vw, bad:bad.slice(0,4)};
"""
for w in (390, 820):
    for p in PAGES:
        r = run(p["slug"], JS, w=w)
        rr = r.get("r") if isinstance(r, dict) else r
        if not rr or rr["sw"] > rr["vw"] or rr["bad"] or r.get("e"):
            print(w, p["slug"], r)
print("fim")
