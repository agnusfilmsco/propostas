# python3 _servidor/build.py  (roda dentro de agnus-inside/)
import json,pathlib
h=pathlib.Path(__file__).parent
t=(h/'template-inside.html').read_text()
logo=(h.parent.parent/'modelo-imersivo'/'logo.js').read_text().strip()
d=json.loads((h.parent/'oferta.json').read_text())
(h.parent/'index.html').write_text(t.replace('__LOGO__',logo).replace('__DATA__',json.dumps(d,ensure_ascii=False)))
