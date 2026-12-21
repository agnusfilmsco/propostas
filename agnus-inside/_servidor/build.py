# python3 _servidor/build.py  (gera index.html e diagnostico/index.html)
import json,pathlib
h=pathlib.Path(__file__).parent; root=h.parent
logo=(root.parent/'modelo-imersivo'/'logo.js').read_text().strip()
oferta=json.loads((root/'oferta.json').read_text())
def out(tpl,data,dest):
    t=(h/tpl).read_text()
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(t.replace('__LOGO__',logo).replace('__DATA__',json.dumps(data,ensure_ascii=False)))
out('template-inside.html',oferta,root/'index.html')
c=json.loads((root/'closer.json').read_text())
for k in ('dor','metodo','comparativo','timeInterno','objecoes'): c.setdefault(k,oferta[k])
c['reel']={k:'../'+v for k,v in oferta['reel'].items()}
out('template-closer.html',c,root/'diagnostico'/'index.html')
