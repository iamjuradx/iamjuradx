"""Rebuild the public examples from synthetic fixtures. Run python evidence.py --check in CI."""
from pathlib import Path
from html import escape
import json
import sys

from eval.check import CASES, evaluate
from lab.replay import SAMPLE, receive

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'eval/fixture.json').read_text())
rows = {r[0]: r for r in evaluate(data)}
crm = {k: value for k, _, _, value in CASES}
seen = {}
history = []
for event in SAMPLE:
    status = receive(seen, event)
    history.append((event.event_id, event.invoice_cop, status, len(seen)))

def save(name, height, body):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}">
<style>text{{font:600 23px Arial,sans-serif;fill:{ink}}}.num{{font: bold 25px monospace}}.label{{font: bold 18px monospace;letter-spacing:1px;fill:{secondary}}}
.trace{{stroke-dasharray:70 950;animation:scan 6s linear infinite}}@keyframes scan{{to{{stroke-dashoffset:-1020}}}}
@media(prefers-reduced-motion:reduce){{.trace{{animation:none}}}}</style>
<rect x="1" y="1" width="998" height="{height-2}" rx="14" fill="{bg}" stroke="{rule}"/>
{body}
<path d="M24 51H976" stroke="{good}" stroke-width="2" class="trace"/>
</svg>"""
    file = ROOT / 'assets' / f'{name}-{lang}-{theme}.svg'
    if '--check' in sys.argv:
        if file.read_text() != svg:
            raise SystemExit(f'Regenerate {file.name} with python evidence.py')
    else:
        file.write_text(svg)

def label(x, y, text, cls='', color=None):
    style = f' style="fill:{color}"' if color else ''
    return f'<text x="{x}" y="{y}" class="{cls}"{style}>{escape(str(text))}</text>'

def money(value):
    return '—' if value is None else f'{value:,}'.replace(',', sep)

def header(columns):
    return ''.join(label(x,34,t,'label') for x,t in columns) + divider(51)

def divider(y):
    return f'<path d="M24 {y}H976" stroke="{rule}"/>'

def caption(x,y,value,color):
    return f'<rect x="{x}" y="{y-25}" width="211" height="37" rx="9" fill="none" stroke="{color}"/>' + label(x+14,y+1,value,'',color)

def render():
    body = header([(24,'ID'),(117,'FACTURA' if es else 'INVOICE'),(325,'IA SIMULADA' if es else 'MOCK AI'),(537,'CRM'),(756,'LECTURA' if es else 'EXTRACTION')])
    for idx, key in enumerate(('F01','F04')):
        _,read,reference,_,ok = rows[key]
        y = 97 + idx*72
        color = good if ok else warn
        body += label(24,y,key,'num',secondary) + label(117,y,money(reference),'num')
        body += label(325,y,money(read),'num',color) + label(537,y,money(crm[key]),'num')
        body += caption(756,y,('Correcta' if es else 'Correct') if ok else ('Incorrecta' if es else 'Incorrect'),color)
        if not idx:
            body += divider(124)
    save('contrast',200,body)
    body = header([(24,'#'),(90,'ID'),(251,'IMPORTE · COP' if es else 'AMOUNT · COP'),(530,'RESULTADO' if es else 'RESULT'),(831,'GUARDADOS' if es else 'STORED')])
    for idx,(key,value,status,count) in enumerate(history):
        y = 90+idx*51
        color = {'DUPLICATE':blue,'CONFLICT':warn,'MATCH':good}.get(status,secondary)
        body += label(24,y,idx+1,'num',secondary) + label(90,y,key,'num') + label(251,y,money(value),'num')
        body += label(530,y,status,'num',color) + label(877,y,count,'num')
        if idx+1<len(history):
            body += divider(y+16)
    save('events',318,body)

for lang in ['es','en']:
    es = lang == 'es'
    sep = '.' if es else ','
    for theme in ['dark','light']:
        if theme == 'dark':
            bg,ink,secondary,rule,good,warn,blue = '#091512','#e6f5ee','#a1b9b4','#293f39','#5ae3aa','#ffb765','#83caff'
        else:
            bg,ink,secondary,rule,good,warn,blue = '#f9fcfb','#142926','#455c56','#c4d8ce','#006443','#944100','#1158a2'
        render()
