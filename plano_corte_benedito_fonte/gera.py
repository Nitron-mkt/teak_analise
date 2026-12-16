# -*- coding: utf-8 -*-
import io
L,C = 1210,2220          # chapa real
PL,PC = 400,1000         # peca
K = 3                    # serra
COL,LIN = 3,2
ESC = 0.17               # mm -> px
OX,OY = 0,0
def px(v): return v*ESC

larg,alt = px(L),px(C)
p=[f'<svg viewBox="-30 -46 {larg+60:.0f} {alt+92:.0f}" xmlns="http://www.w3.org/2000/svg">']
p.append(f'<rect x="0" y="0" width="{larg:.1f}" height="{alt:.1f}" fill="#f4efe6" stroke="#8a6a16" stroke-width="2"/>')
# pecas
n=0
for li in range(LIN):
    for co in range(COL):
        x=px(co*(PL+K)); y=px(li*(PC+K))
        n+=1
        p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{px(PL):.1f}" height="{px(PC):.1f}" rx="2" fill="#e2eef7" stroke="#2f6f9f" stroke-width="1.8"/>')
        cx_,cy_=x+px(PL)/2,y+px(PC)/2
        p.append(f'<text x="{cx_:.1f}" y="{cy_-6:.1f}" font-size="15" font-weight="800" fill="#2f6f9f" text-anchor="middle">{n}</text>')
        p.append(f'<text x="{cx_:.1f}" y="{cy_+10:.1f}" font-size="9.5" fill="#2b3036" text-anchor="middle">400 x 1000</text>')
# sobra inferior
ys=px(LIN*(PC+K)); hs=alt-ys
p.append(f'<rect x="0" y="{ys:.1f}" width="{larg:.1f}" height="{hs:.1f}" rx="2" fill="#e3f2ec" stroke="#1f6f54" stroke-width="1.6" stroke-dasharray="5 3"/>')
p.append(f'<text x="{larg/2:.1f}" y="{ys+hs/2+4:.1f}" font-size="8.5" font-weight="700" fill="#1f6f54" text-anchor="middle">SOBRA 1210 x 214 mm</text>')
# cotas
p.append(f'<text x="{larg/2:.1f}" y="-22" font-size="12" font-weight="800" fill="#14171a" text-anchor="middle">1210 mm</text>')
p.append(f'<line x1="0" y1="-14" x2="{larg:.1f}" y2="-14" stroke="#14171a" stroke-width="1.2"/>')
p.append(f'<text x="-14" y="{alt/2:.1f}" font-size="12" font-weight="800" fill="#14171a" text-anchor="middle" transform="rotate(-90 -14 {alt/2:.1f})">2220 mm</text>')
p.append(f'<line x1="-8" y1="0" x2="-8" y2="{alt:.1f}" stroke="#14171a" stroke-width="1.2"/>')
p.append('</svg>')
svg='\n'.join(p)

CORTES=[('1','Transversal','a 1000 mm da ponta'),('2','Transversal','a 1000 mm da ponta, na sobra'),
        ('3 e 4','Longitudinal','a 400 e 803 mm, na primeira metade'),('5 e 6','Longitudinal','a 400 e 803 mm, na segunda metade')]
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
.dr{{width:88mm;display:flex;align-items:center;justify-content:center}} .dr svg{{max-height:100%;max-width:100%}}
.col{{flex:1;display:flex;flex-direction:column;gap:3.4mm;min-height:0}}
.bx{{border:1.1pt solid;border-radius:1.6mm;padding:2.6mm 3.2mm}}
.bx h2{{font-size:8.2pt;font-weight:800;letter-spacing:.03em;text-transform:uppercase;margin-bottom:1.8mm}}
table{{width:100%;border-collapse:collapse;font-size:8pt}}
td,th{{padding:1mm 0;text-align:left;vertical-align:top}}
th{{font-size:7pt;color:#50565d;text-transform:uppercase;letter-spacing:.04em;border-bottom:.5pt solid #d8dbdf}}
td.n{{font-weight:800;width:16mm}} td.d{{color:#50565d}}
.tot td{{font-size:8.6pt}} .tot td.v{{text-align:right;font-weight:800}}
.tot tr.g td{{border-top:.8pt solid #14171a;padding-top:1.6mm;font-size:10pt}}
.ft{{margin-top:3mm;border-top:.5pt solid #d8dbdf;padding-top:2mm;font-size:7.2pt;color:#50565d;
display:flex;justify-content:space-between}}
</style></head><body>
<div class="hd"><div><h1>PLANO DE CORTE</h1>
<div class="sub">Painel longo teca 1200 x 2200 x 25 mm, ref. 722.001.M00</div></div>
<div class="meta"><b>Teak Brazil</b><br>Peça final 400 x 1000 mm &middot; 6 peças por chapa</div></div>
<div class="row">
<div class="dr">{svg}</div>
<div class="col">
<div class="bx" style="border-color:#2f6f9f"><h2>Sequência de corte, 6 passadas</h2>
<table><tr><th>Passada</th><th>Tipo</th><th>Posição</th></tr>{linhas}</table></div>
<div class="bx" style="border-color:#8a6a16"><h2>Por chapa</h2>
<table class="tot">
<tr><td>Painel 722.001.M00</td><td class="v">R$ 1.068,17</td></tr>
<tr><td>Serviço de corte, 6 passadas a R$ 3,50</td><td class="v">R$ 21,00</td></tr>
<tr class="g"><td>Total por chapa</td><td class="v">R$ 1.089,17</td></tr>
<tr><td>Custo por peça de 400 x 1000</td><td class="v">R$ 181,53</td></tr>
</table></div>
<div class="bx" style="border-color:#1f6f54"><h2>Para 50 peças</h2>
<table class="tot">
<tr><td>9 chapas, rendendo 54 peças</td><td class="v">R$ 9.613,53</td></tr>
<tr><td>54 passadas de serra</td><td class="v">R$ 189,00</td></tr>
<tr class="g"><td>Total</td><td class="v">R$ 9.802,53</td></tr>
</table></div>
</div></div>
<div class="ft"><span><b>Painel de 25 mm é sob encomenda, entra em programação.</b> Aproveitamento de 89,3%. As 9 sobras de 1210 x 214 mm vão junto no pedido.</span>
<span>Medida real de produção 1210 x 2220 mm &middot; serra de 3 mm</span></div>
</body></html>'''
io.open('corte.html','w',encoding='utf-8').write(html)
print('ok')
