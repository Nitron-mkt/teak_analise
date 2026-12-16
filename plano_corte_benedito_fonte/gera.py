# -*- coding: utf-8 -*-
import io
L,C,K = 1210,2220,3
PL = 400
FILAS = [1000,600,600]
COL = 3
ESC = 0.165
def px(v): return v*ESC
larg,alt = px(L),px(C)
p=[f'<svg viewBox="-34 -48 {larg+68:.0f} {alt+96:.0f}" xmlns="http://www.w3.org/2000/svg">']
p.append(f'<rect x="0" y="0" width="{larg:.1f}" height="{alt:.1f}" fill="#f4efe6" stroke="#8a6a16" stroke-width="2"/>')
cores={1000:('#e2eef7','#2f6f9f'),600:('#fbf2dc','#8a6a16')}
n1=n6=0; y=0
for f in FILAS:
    for co in range(COL):
        x=px(co*(PL+K))
        fl,tr=cores[f]
        p.append(f'<rect x="{x:.1f}" y="{px(y):.1f}" width="{px(PL):.1f}" height="{px(f):.1f}" rx="2" fill="{fl}" stroke="{tr}" stroke-width="1.8"/>')
        cx_,cy_=x+px(PL)/2,px(y)+px(f)/2
        p.append(f'<text x="{cx_:.1f}" y="{cy_+1:.1f}" font-size="10" font-weight="700" fill="{tr}" text-anchor="middle">400 x {f}</text>')
    y+=f+K
ys=px(y); hs=alt-ys
if hs>2:
    p.append(f'<rect x="0" y="{ys:.1f}" width="{larg:.1f}" height="{hs:.1f}" fill="#eceef0" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 3"/>')
p.append(f'<text x="{larg/2:.1f}" y="-24" font-size="12" font-weight="800" fill="#14171a" text-anchor="middle">1210 mm</text>')
p.append(f'<line x1="0" y1="-15" x2="{larg:.1f}" y2="-15" stroke="#14171a" stroke-width="1.2"/>')
p.append(f'<text x="-16" y="{alt/2:.1f}" font-size="12" font-weight="800" fill="#14171a" text-anchor="middle" transform="rotate(-90 -16 {alt/2:.1f})">2220 mm</text>')
p.append(f'<line x1="-9" y1="0" x2="-9" y2="{alt:.1f}" stroke="#14171a" stroke-width="1.2"/>')
p.append('</svg>')
svg='\n'.join(p)

CORTES=[('1 a 3','Transversal','a 1000, 600 e 600 mm, nessa ordem'),
        ('4 a 9','Longitudinal','a 400 e 803 mm, em cada uma das três faixas')]
linhas=''.join(f'<tr><td class="n">{a}</td><td>{b}</td><td class="d">{c}</td></tr>' for a,b,c in CORTES)

html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Plano de corte Benedito</title>
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:#fff;color:#14171a;
width:297mm;height:210mm;padding:8mm 9mm 6mm;display:flex;flex-direction:column;overflow:hidden}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.1pt solid #14171a;
padding-bottom:2.4mm;margin-bottom:4mm}}
h1{{font-size:14pt;letter-spacing:.04em;font-weight:800}}
.sub{{font-size:8pt;color:#50565d;margin-top:.8mm}}
.meta{{text-align:right;font-size:7.4pt;color:#50565d;line-height:1.5}} .meta b{{color:#14171a}}
.row{{flex:1;display:flex;gap:7mm;min-height:0}}
.dr{{width:86mm;display:flex;align-items:center;justify-content:center}} .dr svg{{max-height:100%;max-width:100%}}
.col{{flex:1;display:flex;flex-direction:column;gap:3.4mm;min-height:0}}
.bx{{border:1.1pt solid;border-radius:1.6mm;padding:2.6mm 3.2mm}}
.bx h2{{font-size:8.2pt;font-weight:800;letter-spacing:.03em;text-transform:uppercase;margin-bottom:1.8mm}}
table{{width:100%;border-collapse:collapse;font-size:8pt}}
td,th{{padding:1mm 0;text-align:left;vertical-align:top}}
th{{font-size:7pt;color:#50565d;text-transform:uppercase;letter-spacing:.04em;border-bottom:.5pt solid #d8dbdf}}
td.n{{font-weight:800;width:17mm}} td.d{{color:#50565d}}
.tot td.v{{text-align:right;font-weight:800}}
.tot tr.g td{{border-top:.8pt solid #14171a;padding-top:1.6mm;font-size:10pt}}
.ft{{margin-top:3mm;border-top:.5pt solid #d8dbdf;padding-top:2mm;font-size:7.2pt;color:#50565d;
display:flex;justify-content:space-between}}
</style></head><body>
<div class="hd"><div><h1>PLANO DE CORTE</h1>
<div class="sub">Painel longo teca 1200 x 2200 x 25 mm, ref. 722.001.M00</div></div>
<div class="meta"><b>Teak Brazil</b> &middot; Benedito Paulino<br>
3 peças de 400 x 1000 e 6 de 400 x 600 por chapa</div></div>
<div class="row">
<div class="dr">{svg}</div>
<div class="col">
<div class="bx" style="border-color:#2f6f9f"><h2>Sequência de corte, 9 passadas por chapa</h2>
<table><tr><th>Passada</th><th>Tipo</th><th>Posição</th></tr>{linhas}</table></div>
<div class="bx" style="border-color:#8a6a16"><h2>Por chapa</h2>
<table class="tot">
<tr><td>Painel 722.001.M00</td><td class="v">R$ 1.068,17</td></tr>
<tr><td>Serviço de corte, 9 passadas a R$ 3,50</td><td class="v">R$ 31,50</td></tr>
<tr class="g"><td>Total por chapa</td><td class="v">R$ 1.099,67</td></tr>
</table></div>
<div class="bx" style="border-color:#1f6f54"><h2>Pedido completo, 17 chapas</h2>
<table class="tot">
<tr><td>51 peças de 400 x 1000 e 102 de 400 x 600</td><td class="v"></td></tr>
<tr><td>Material</td><td class="v">R$ 18.158,89</td></tr>
<tr><td>Serviço de corte, 153 passadas</td><td class="v">R$ 535,50</td></tr>
<tr class="g"><td>Valor total</td><td class="v">R$ 18.694,39</td></tr>
</table></div>
</div></div>
<div class="ft"><span><b>Aproveitamento de 98,3%.</b> O cliente pediu 50 de 1000 e 100 de 600, e a chapa rende exatamente na proporção de 1 para 2.</span>
<span>Painel de 25 mm é sob encomenda &middot; medida real 1210 x 2220 mm &middot; serra de 3 mm</span></div>
</body></html>'''
io.open('corte.html','w',encoding='utf-8').write(html)
print('ok')
