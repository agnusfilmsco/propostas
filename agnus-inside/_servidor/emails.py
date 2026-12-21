# Gera os e-mails do Agnus Inside (HTML compatível com Gmail/Outlook).
# Saída: agnus-inside/emails/{confirmacao,selecionado}.html (com {{nome}} e {{empresa}}) e prévias.
import pathlib, json
R = pathlib.Path(__file__).parent.parent
BASE = "https://agnusfilmsco.github.io/propostas/agnus-inside"
O = "#F43A0F"; K = "#0C0C0C"; S = "#E9E3DA"; G = "#1C1C1C"
F = "font-family:'Helvetica Neue',Helvetica,Arial,sans-serif"
CASES = [
 ("CASE", "Grupo Attos: Verano", "https://vimeo.com/1218396091/64d18f686f", "https://i.vimeocdn.com/video/2190311892-3168be4e38d2b4b1138315bf82566325294f6fe81853bbf376c37a6e6ce8059a-d_640?region=us"),
 ("CASE", "AVDN Sports: temporada de torneios", "https://vimeo.com/1173027290/b9e75b26ae", "https://i.vimeocdn.com/video/2133068709-2e93f956bf1a3df8161f6cfb6a7e4f44426967aa3e19bcf9460941c18491b31e-d_640?region=us"),
 ("INSTAGRAM", "Os bastidores da Agnus, toda semana", "https://www.instagram.com/agnus_films/", f"https://agnusfilmsco.github.io/propostas/grupo-attos-2026599/media/demoreel-capa.jpg"),
]
def pixels(seed):
    # faixa de "pixels" no estilo da referência, com as cores da Agnus
    cores = ["#151515", "#101010", "#1a1a1a", O, "#151515", "#0d0d0d", S, "#1a1a1a", "#2a2a2a", "#101010", "#6b2a17", "#151515"]
    rows = ""
    for r in range(3):
        tds = "".join(f'<td width="50" height="34" style="background:{cores[(i*7+r*5+seed)%len(cores)]};font-size:0;line-height:0">&nbsp;</td>' for i in range(14))
        rows += f"<tr>{tds}</tr>"
    return f'<table role="presentation" width="700" cellpadding="0" cellspacing="0" border="0" style="width:700px;max-width:100%">{rows}</table>'
def card(kick, titulo, link, img):
    return f'''<tr><td style="padding:10px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td width="200" valign="middle"><a href="{link}" target="_blank"><img src="{img}" width="200" alt="" style="display:block;width:200px;max-width:100%;height:auto;border-radius:12px;border:0"></a></td>
<td valign="middle" style="padding-left:18px;{F}"><span style="display:inline-block;background:{O};color:{K};font-size:11px;font-weight:700;letter-spacing:.06em;padding:3px 7px;border-radius:4px">{kick}</span>
<p style="margin:8px 0 0;font-size:15px;line-height:1.35;font-weight:700"><a href="{link}" target="_blank" style="color:{K};text-decoration:underline">{titulo}</a></p></td></tr></table></td></tr>'''
def passos(itens):
    return "".join(f'''<tr><td style="padding:12px 0;border-top:1px solid #e6e1da;{F}"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td width="44" valign="top" style="{F};font-size:13px;font-weight:700;color:{O}">{n}</td>
<td valign="top" style="{F}"><b style="font-size:16px;color:{K}">{t}</b><br><span style="font-size:14px;line-height:1.45;color:#5c5853">{d}</span></td></tr></table></td></tr>''' for n,t,d in itens)
def email(pre, abertura, titulo, texto, hero_link, hero_img, hero_txt, bloco_titulo, bloco, visao, faixa_txt, faixa_btn, faixa_link, seed):
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><title>{titulo}</title></head>
<body style="margin:0;padding:0;background:{K}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{K}"><tr><td align="center" style="padding:0">
{pixels(seed)}
<table role="presentation" width="560" cellpadding="0" cellspacing="0" border="0" style="width:560px;max-width:94%;background:#ffffff;border-radius:18px;margin-top:-60px">
<tr><td style="padding:34px 32px 10px;{F};color:{K}">
<p style="margin:0;font-size:15px;line-height:1.5">{abertura}</p>
<h1 style="margin:18px 0 0;font-size:30px;line-height:1.02;letter-spacing:-.03em;font-weight:800;text-transform:uppercase">{titulo}</h1>
<p style="margin:14px 0 0;font-size:15px;line-height:1.55;color:#3d3a36">{texto}</p></td></tr>
<tr><td style="padding:18px 32px 0"><a href="{hero_link}" target="_blank"><img src="{hero_img}" width="496" alt="" style="display:block;width:100%;height:auto;border-radius:14px;border:0"></a>
<p style="margin:12px 0 0;text-align:center;{F};font-size:16px;font-weight:700"><a href="{hero_link}" target="_blank" style="color:{K}">{hero_txt}</a></p></td></tr>
<tr><td style="padding:26px 32px 0;{F}"><p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{O}">{bloco_titulo}</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{bloco}</table></td></tr>
<tr><td style="padding:22px 32px 0;{F}"><p style="margin:0 0 4px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{O}">Para ir além</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{"".join(card(*c) for c in CASES)}</table></td></tr>
<tr><td style="padding:22px 32px 26px;{F};font-size:14px;line-height:1.55;color:#3d3a36"><b style="color:{K}">A nossa visão:</b> {visao}</td></tr>
<tr><td style="background:{O};border-radius:0 0 18px 18px;padding:24px 32px;{F}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td valign="middle" style="{F};font-size:24px;font-weight:800;letter-spacing:-.04em;color:{K};text-transform:uppercase;line-height:.95" width="150">Agnus<br>Inside*</td>
<td valign="middle" style="{F};padding-left:14px"><p style="margin:0;font-size:13px;line-height:1.45;color:{K}">{faixa_txt}</p>
<a href="{faixa_link}" target="_blank" style="display:inline-block;margin-top:12px;background:{K};color:#ffffff;font-size:13px;font-weight:700;text-decoration:none;padding:11px 18px;border-radius:999px">{faixa_btn}</a></td></tr></table></td></tr>
</table>
{pixels(seed+3)}
<table role="presentation" width="560" cellpadding="0" cellspacing="0" border="0" style="width:560px;max-width:94%"><tr><td align="center" style="padding:26px 0 40px;{F};color:#8d8a85;font-size:11px;line-height:1.6">
<img src="{BASE}/emails/logo-agnus.png" width="120" alt="AGNUS" style="display:block;width:120px;height:auto;border:0;margin:0 auto 14px">
<a href="https://www.instagram.com/agnus_films/" style="color:#e9e3da">@agnus_films</a><br>
Agnus Films · The Story Company · Brasília, desde 2020<br>
Você recebeu este e-mail porque se inscreveu no Agnus Inside.</td></tr></table>
</td></tr></table></body></html>'''
REEL = f"https://agnusfilmsco.github.io/propostas/grupo-attos-2026599/media/demoreel-campanhas-2026.mp4"
REEL_IMG = f"https://agnusfilmsco.github.io/propostas/grupo-attos-2026599/media/demoreel-capa.jpg"
conf = email(
 "Recebemos sua inscrição. Agora começa a análise do nosso time.",
 "Oi, {{nome}}! Tudo certo?",
 "Inscrição recebida.",
 "Obrigado por inscrever a {{empresa}} no Agnus Inside. Estamos escolhendo só 3 marcas para a turma fundadora de 2027, então o nosso time olha cada inscrição com calma. Enquanto isso, vale assistir ao que a gente faz:",
 REEL, REEL_IMG, "Assista ao demoreel da Agnus →",
 "O que acontece agora",
 passos([("01","Análise","Nosso time estuda a sua marca e o momento dela. Resposta em até 2 dias úteis."),
         ("02","Diagnóstico","Se a marca tiver o perfil da turma, você recebe o convite para uma conversa de 45 minutos."),
         ("03","Proposta","No diagnóstico apresentamos o plano para os 3 meses e a condição de fundador.")]),
 "comunicação não é volume de post. É direção, narrativa e constância. Por isso um só time pensa, grava, edita e publica.",
 "3 vagas · turma fundadora 2027. Releia como funciona o método enquanto a gente analisa.",
 "Conhecer o método", f"{BASE}/", 0)
sel = email(
 "A sua marca foi selecionada para o diagnóstico do Agnus Inside.",
 "Oi, {{nome}}! Temos uma boa notícia.",
 "Sua marca foi selecionada.",
 "Analisamos a inscrição da {{empresa}} e a marca tem o perfil da turma fundadora do Agnus Inside. O próximo passo é o diagnóstico: uma conversa de 45 minutos sobre o momento da marca, o que você quer alcançar e como o Inside pode ajudar. Na mesma conversa apresentamos a proposta completa, com valores.",
 "mailto:agnusfilmsco@gmail.com?subject=Diagn%C3%B3stico%20Agnus%20Inside%20%C2%B7%20{{empresa_url}}&body=Ol%C3%A1!%20Os%20melhores%20hor%C3%A1rios%20para%20mim%20s%C3%A3o%3A%20",
 REEL_IMG, "Responder com 2 horários para o diagnóstico →",
 "Para aproveitar melhor a conversa",
 passos([("01","Seus números","Faturamento, ticket médio e de onde vêm os clientes hoje. Pode ser aproximado."),
         ("02","Suas referências","Duas ou três marcas cuja comunicação você admira, de qualquer segmento."),
         ("03","Quem decide","Traga quem participa da decisão. Assim a gente já sai da conversa com o caminho definido.")]),
 "a sua marca não precisa de mais um post. Precisa de uma história contada com direção, todo mês.",
 "Você está entre as marcas pré-selecionadas para as 3 vagas da turma fundadora.",
 "Escolher horário", "mailto:agnusfilmsco@gmail.com?subject=Diagn%C3%B3stico%20Agnus%20Inside", 5)
out = R/"emails"; out.mkdir(exist_ok=True)
(out/"confirmacao.html").write_text(conf); (out/"selecionado.html").write_text(sel)
demo = {"{{nome}}":"Ana","{{empresa}}":"Sua Marca","{{empresa_url}}":"Sua%20Marca"}
for n,h in (("confirmacao",conf),("selecionado",sel)):
    for k,v in demo.items(): h=h.replace(k,v)
    (out/f"{n}-previa.html").write_text(h.replace("<head>",'<head><meta name="robots" content="noindex">',1))
print("ok")
