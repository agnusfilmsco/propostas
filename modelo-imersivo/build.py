"""Gera uma página no Padrão Imersivo da Agnus.
Uso: python3 modelo-imersivo/build.py modelo-imersivo/exemplo-proposta.json <pasta>/index.html
"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
data, out = sys.argv[1:3]
d = json.load(open(data))
t = open(os.path.join(here, "template.html")).read()
t = t.replace("__LOGO__", open(os.path.join(here, "logo.js")).read())
t = t.replace("__TITLE__", d.pop("_title")).replace("__DESC__", d.pop("_desc"))
t = t.replace("__DATA__", json.dumps(d, ensure_ascii=False, indent=1))
open(out, "w").write(t)
print("ok", out)
