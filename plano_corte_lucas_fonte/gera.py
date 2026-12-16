# -*- coding: utf-8 -*-
import io
L,C,K = 1210,2520,3
PL,PC = 300,500
COL,LIN = 4,5
E = 0.205
def X(v): return v*E
W,H = X(L),X(C)
AZ=('#e3eefa','#2f6f9f')
p=[f'<svg viewBox="-16 -18 {W+120:.0f} {H+36:.0f}" xmlns="http://www.w3.org/2000/svg">']
p.append('<defs><pattern id="h" width="6" height="6" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
         '<line x1="0" y1="0" x2="0" y2="6" stroke="#c6cbd1" stroke-width="1.6"/></pattern></defs>')
p.append(f'<rect x="0" y="0" width="{W:.1f}" height="{H:.1f}" fill="url(#h)" stroke="#b9bec4" stroke-width="1"/>')
for li in range(LIN):
    for co in range(COL):
        x,y=X(co*(PL+K)),X(li*(PC+K))
        p.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{X(PL):.2f}" height="{X(PC):.2f}" fill="{AZ[0]}" stroke="{AZ[1]}" stroke-width="1.1"/>')
        p.append(f'<text x="{x+X(PL)/2:.2f}" y="{y+X(PC)/2+3:.2f}" font-size="8.6" font-weight="700" fill="{AZ[1]}" text-anchor="middle">300 &#215; 500</text>')
def circ(cx,cy,n):
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="7.6" fill="#c8362a"/>'
            f'<text x="{cx:.2f}" y="{cy+2.9:.2f}" font-size="8.6" font-weight="800" fill="#fff" text-anchor="middle">{n}</text>')
n=1
for li in range(1,LIN):
    yv=X(li*(PC+K))-X(K)/2
    p.append(f'<line x1="0" y1="{yv:.2f}" x2="{W:.2f}" y2="{yv:.2f}" stroke="#c8362a" stroke-width="1.4" stroke-dasharray="5 3"/>')
    p.append(circ(W+14,yv,n)); n+=1
for li in range(LIN):
    y0,y1=X(li*(PC+K)),X(li*(PC+K)+PC)
    for co in range(1,COL):
        xv=X(co*(PL+K))-X(K)/2
        p.append(f'<line x1="{xv:.2f}" y1="{y0:.2f}" x2="{xv:.2f}" y2="{y1:.2f}" stroke="#c8362a" stroke-width="1.4" stroke-dasharray="5 3"/>')
        p.append(circ(xv,y0+11,n)); n+=1
p.append(f'<text x="{W/2:.1f}" y="-6" font-size="9" font-weight="700" fill="#50565d" text-anchor="middle">1210 mm</text>')
p.append(f'<text x="-8" y="{H/2:.1f}" font-size="9" font-weight="700" fill="#50565d" text-anchor="middle" transform="rotate(-90 -8 {H/2:.1f})">2520 mm</text>')
p.append('</svg>')
svg='\n'.join(p)
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Plano de corte</title>
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:#fff;color:#14171a;
width:297mm;height:210mm;padding:8mm 9mm 6mm;display:flex;flex-direction:column;overflow:hidden}}
.hd{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1pt solid #14171a;
padding-bottom:2.6mm;margin-bottom:3.4mm}}
h1{{font-size:14.5pt;letter-spacing:.03em;font-weight:800}}
.sub{{font-size:8pt;color:#50565d;margin-top:1mm}}
.meta{{text-align:right;font-size:7.6pt;color:#50565d;line-height:1.6}} .meta b{{color:#14171a}}
.row{{flex:1;display:flex;gap:9mm;min-height:0}}
.card{{flex:none;width:108mm;border:.8pt solid #d8dbdf;border-radius:1.4mm;padding:3mm;display:flex;flex-direction:column}}
.ch{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2.4mm}}
.ch .t{{font-size:8.4pt;font-weight:800}} .ch .t span{{font-weight:400;color:#50565d}}
.ch .p{{font-size:8pt;font-weight:800;color:#c8362a}}
.dr{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}}
.dr svg{{max-height:100%;max-width:100%}}
.side{{flex:1;display:flex;flex-direction:column;gap:3.2mm;min-height:0}}
.bx{{border:.8pt solid #d8dbdf;border-radius:1.4mm;padding:2.8mm 3.4mm}}
.bx h2{{font-size:7.8pt;font-weight:800;letter-spacing:.04em;text-transform:uppercase;margin-bottom:2mm}}
table{{width:100%;border-collapse:collapse;font-size:8.2pt}}
td{{padding:1.1mm 0;vertical-align:top}} td.v{{text-align:right;font-weight:700}}
td.n{{font-weight:800;color:#c8362a;width:15mm}} td.d{{color:#50565d}}
.ft{{margin-top:3mm;border-top:.5pt solid #d8dbdf;padding-top:2.2mm;display:flex;justify-content:space-between;gap:6mm}}
.lg{{font-size:7.4pt;display:flex;align-items:center;gap:1.4mm;color:#3a4046}}
.lg i{{width:3.2mm;height:3.2mm;border:1pt solid;display:inline-block;border-radius:.4mm}}
.nt{{font-size:7pt;color:#50565d;text-align:right;line-height:1.6}}
</style></head><body>
<div class="hd"><div><h1>PLANO DE CORTE</h1>
<div class="sub">Lucas Magno &middot; 20 tábuas de 300 &#215; 500 mm &middot; medidas em mm</div></div>
<div class="meta"><b>REF. 636.001.M00</b> &middot; PAINEL LONGO TECA FJL 1200 &#215; 2500 &#215; 18 mm<br>
1 chapa &middot; 19 passadas de serra &middot; serra de 3 mm<br>
Medida real de produção <b>1210 &#215; 2520 mm</b></div></div>
<div class="row">
<div class="card">
<div class="ch"><div class="t">CHAPA 1 de 1 <span>&middot; 20 peças &middot; aproveitamento 98,4%</span></div>
<div class="p">19 passadas</div></div>
<div class="dr">{svg}</div></div>
<div class="side">
<div class="bx"><h2>Ordem de execução</h2>
<table>
<tr><td class="n">1 a 4</td><td>Transversais<div class="d">a cada 500 mm, soltando as cinco faixas</div></td></tr>
<tr><td class="n">5 a 19</td><td>Longitudinais<div class="d">a 300, 603 e 906 mm dentro de cada faixa, soltando as quatro colunas</div></td></tr>
</table></div>
<div class="bx"><h2>Rendimento</h2>
<table>
<tr><td>Colunas de 300 mm</td><td class="v">4</td></tr>
<tr><td>Faixas de 500 mm</td><td class="v">5</td></tr>
<tr><td>Peças de 300 &#215; 500 &#215; 18 mm</td><td class="v">20</td></tr>
<tr><td>Passadas de serra</td><td class="v">19</td></tr>
</table></div>
</div></div>
<div class="ft"><span class="lg"><i style="background:#e3eefa;border-color:#2f6f9f"></i><b>20 pç</b> &nbsp;300 &#215; 500</span>
<div class="nt">Linha vermelha tracejada é passada de serra, numerada na <b>ordem de execução</b>.<br>
<b>A sobra do corte é entregue junto com as peças.</b><br>
Aproveitamento de <b>98,4%</b>, sobram apenas 1 mm na largura e 8 mm no comprimento.</div></div>
</body></html>'''
io.open('corte.html','w',encoding='utf-8').write(html)
print('ok')
