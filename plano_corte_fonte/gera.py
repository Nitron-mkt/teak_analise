# -*- coding: utf-8 -*-
W, H = 2220, 1210          # chapa deitada, medida real de producao

CORES = {
 'A': ('#2f6f9f', '#dcebf5'), 'B': ('#2e7d57', '#dcefe5'),
 'C': ('#a8761f', '#f7ecd7'), 'D': ('#6b4c9a', '#e8e1f3'),
 'E': ('#1f7a7a', '#d9eded'), 'F': ('#a9445c', '#f6dfe4'),
}

PF  = ('F', 1503, 0, 600, 1100, '1100 x 600')
SB2 = [(2103, 0, 117, 1100), (1503, 1103, 717, 107)]
CF  = [('h', 1100, 1503, 2220), ('v', 2103, 0, 1100)]

CHAPAS = [
 {'n':1, 'pc':[('A',0,0,1500,1100,'1500 x 1100'), ('C',0,1103,1500,70,'1500 x 70'), PF],
  'sb':[(0,1173,1500,37)] + SB2,
  'ct':[('v',1500,0,1210), ('h',1100,0,1500), ('h',1173,0,1500)] + CF},
 {'n':2, 'pc':[('A',0,0,1500,1100,'1500 x 1100'), ('C',0,1103,1500,70,'1500 x 70'), PF],
  'sb':[(0,1173,1500,37)] + SB2,
  'ct':[('v',1500,0,1210), ('h',1100,0,1500), ('h',1173,0,1500)] + CF},
 {'n':3, 'pc':[('B',0,0,1500,250,'1500 x 250'), ('B',0,253,1500,250,'1500 x 250'),
               ('D',0,506,1500,200,'1500 x 200'), ('E',0,709,1500,400,'1500 x 400'), PF],
  'sb':[(0,1109,1500,101)] + SB2,
  'ct':[('v',1500,0,1210), ('h',250,0,1500), ('h',503,0,1500),
        ('h',706,0,1500), ('h',1109,0,1500)] + CF},
 {'n':4, 'pc':[('D',0,0,1500,200,'1500 x 200'), ('E',0,203,1500,400,'1500 x 400'), PF],
  'sb':[(0,603,1500,607)] + SB2,
  'ct':[('v',1500,0,1210), ('h',200,0,1500), ('h',603,0,1500)] + CF},
]

def svg(ch):
    M = 190
    o = [f'<svg viewBox="-{M} -{M} {W+M+36} {H+M+36}" xmlns="http://www.w3.org/2000/svg">',
         '<defs><pattern id="hx" width="42" height="42" patternTransform="rotate(45)" '
         'patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="42" '
         'stroke="#cdd0d5" stroke-width="11"/></pattern></defs>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fbfbfc" stroke="#1a1d21" stroke-width="8"/>']
    for x, y, w, h in ch['sb']:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hx)" stroke="#b4b8be" stroke-width="3"/>')
        if w >= 400 and h >= 300:
            o.append(f'<text x="{x+w/2}" y="{y+h/2+20}" text-anchor="middle" font-size="60" '
                     f'fill="#7d838a" font-weight="600">sobra {w} x {h}</text>')
    for k, x, y, w, h, lab in ch['pc']:
        tr, fl = CORES[k]
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fl}" stroke="{tr}" stroke-width="7"/>')
        fs = 44 if h < 110 else (64 if h < 290 else 84)
        o.append(f'<text x="{x+w/2}" y="{y+h/2+fs*0.35:.0f}" text-anchor="middle" font-size="{fs}" '
                 f'fill="{tr}" font-weight="700">{lab}</text>')
    usados = []
    for i, c in enumerate(ch['ct'], 1):
        t, pos, a, b = c
        if t == 'h':
            o.append(f'<line x1="{a}" y1="{pos}" x2="{b}" y2="{pos}" stroke="#d0342c" stroke-width="8" stroke-dasharray="34 22"/>')
            bx, by = a + 150, pos
            while any(abs(bx-ux) < 155 and abs(by-uy) < 155 for ux, uy in usados): bx += 160
        else:
            o.append(f'<line x1="{pos}" y1="{a}" x2="{pos}" y2="{b}" stroke="#d0342c" stroke-width="8" stroke-dasharray="34 22"/>')
            bx, by = pos, a + 150
            while any(abs(bx-ux) < 155 and abs(by-uy) < 155 for ux, uy in usados): by += 160
        usados.append((bx, by))
        o.append(f'<circle cx="{bx}" cy="{by}" r="60" fill="#d0342c" stroke="#fff" stroke-width="9"/>')
        o.append(f'<text x="{bx}" y="{by+25}" text-anchor="middle" font-size="72" fill="#fff" font-weight="700">{i}</text>')
    o.append('</svg>')
    return '\n'.join(o)

cards = []
for ch in CHAPAS:
    ap = sum(w*h for _,_,_,w,h,_ in ch['pc']) / (W*H) * 100
    cards.append(f'''<div class="ch">
<div class="chh"><span class="cht">CHAPA {ch['n']} de 4</span>
<span class="chm">{len(ch['pc'])} peças &middot; aproveitamento {ap:.1f}%</span>
<span class="chp">{len(ch['ct'])} passadas</span></div>
<div class="chs">{svg(ch)}</div></div>''')

leg = [('A','2 pç','1500 x 1100'),('B','2 pç','1500 x 250'),('C','2 pç','1500 x 70'),
       ('D','2 pç','1500 x 200'),('E','2 pç','1500 x 400'),('F','4 pç','1100 x 600')]
legh = ''.join(f'<span class="lg"><i style="background:{CORES[k][1]};border-color:{CORES[k][0]}"></i>'
               f'<b>{q}</b> {d}</span>' for k,q,d in leg)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Plano de Corte</title>
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:#fff;color:#14171a;width:297mm;height:210mm;padding:6.5mm 8mm;overflow:hidden;
display:flex;flex-direction:column}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;
border-bottom:1.1pt solid #14171a;padding-bottom:2mm;margin-bottom:3mm}}
h1{{font-size:14pt;letter-spacing:.055em;font-weight:800}}
.sub{{font-size:8pt;color:#50565d;margin-top:.8mm}}
.meta{{text-align:right;font-size:7.4pt;color:#50565d;line-height:1.45}}
.meta b{{color:#14171a}}
.grid{{flex:1;display:grid;grid-template-columns:repeat(2,126mm);justify-content:space-between;gap:2.4mm;align-content:start}}
.chh{{display:flex;align-items:baseline;gap:2.6mm;margin-bottom:1mm}}
.cht{{font-size:8pt;font-weight:800;letter-spacing:.04em}}
.chm{{font-size:6.9pt;color:#50565d;flex:1}}
.chp{{font-size:6.9pt;color:#d0342c;font-weight:700}}
.chs{{border:.5pt solid #d8dbdf;padding:1.3mm;background:#fff}}
.chs svg{{width:100%;display:block}}
.ft{{margin-top:2mm;border-top:.5pt solid #d8dbdf;padding-top:2.2mm;
display:flex;justify-content:space-between;align-items:flex-start;gap:7mm}}
.lgs{{display:flex;flex-wrap:wrap;gap:1.2mm 4.4mm;max-width:168mm}}
.lg{{font-size:7pt;display:flex;align-items:center;gap:1.2mm;color:#3a4046}}
.lg i{{width:3mm;height:3mm;border:.9pt solid;display:inline-block;border-radius:.4mm}}
.lg b{{color:#14171a}}
.nt{{font-size:6.6pt;color:#50565d;line-height:1.42;text-align:right;min-width:86mm}}
.nt b{{color:#14171a}}
</style></head><body>
<div class="hd">
<div><h1>PLANO DE CORTE</h1>
<div class="sub">Balcão 3 m em 2 módulos &middot; 14 peças &middot; 8,70 m&sup2; líquidos &middot; medidas em mm</div></div>
<div class="meta">
<b>REF. 635.001.M00</b> &middot; PAINEL LONGO TECA FJL 1200 x 2200 x 18 mm<br>
4 chapas &middot; 22 passadas de serra &middot; serra de 3 mm<br>
Medida real de produção <b>2220 x 1210 mm</b>
</div></div>
<div class="grid">{''.join(cards)}</div>
<div class="ft">
<div class="lgs">{legh}</div>
<div class="nt">
Linha vermelha tracejada é passada de serra, numerada na <b>ordem de execução</b>.<br>
Área hachurada é sobra, entregue ao cliente.<br>
Aproveitamento total <b>80,9%</b> &middot; 8,70 m&sup2; úteis de 10,74 m&sup2;.
</div></div>
</body></html>'''

open('/tmp/claude-0/-home-user-teak-analise/93138419-2a12-5faf-9c63-b83edfd5b241/scratchpad/corte/plano.html','w',encoding='utf-8').write(html)
tot = sum(sum(w*h for _,_,_,w,h,_ in c['pc']) for c in CHAPAS)/1e6
print('m2 total', tot, '| pecas', sum(len(c['pc']) for c in CHAPAS), '| passadas', sum(len(c['ct']) for c in CHAPAS))
