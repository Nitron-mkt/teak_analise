# -*- coding: utf-8 -*-
import io
L,C,K = 1210,2220,3
PL,COL = 400,3
FILAS=[1000,600,600]
E = 0.235                      # escala mm -> unidade svg
def X(v): return v*E
W,H = X(L),X(C)
AZ=('#e3eefa','#2f6f9f'); AM=('#fdf3dc','#a8781a')
p=[f'<svg viewBox="-16 -16 {W+112:.0f} {H+32:.0f}" xmlns="http://www.w3.org/2000/svg">']
p.append(f'<rect x="0" y="0" width="{W:.1f}" height="{H:.1f}" fill="#fff" stroke="#b9bec4" stroke-width="1"/>')
# pecas
y=0
for f in FILAS:
    fl,tr = (AZ if f==1000 else AM)
    for co in range(COL):
        x=X(co*(PL+K))
        p.append(f'<rect x="{x:.2f}" y="{X(y):.2f}" width="{X(PL):.2f}" height="{X(f):.2f}" fill="{fl}" stroke="{tr}" stroke-width="1.1"/>')
        p.append(f'<text x="{x+X(PL)/2:.2f}" y="{X(y)+X(f)/2+3:.2f}" font-size="9.5" font-weight="700" fill="{tr}" text-anchor="middle">400 &#215; {f}</text>')
    y+=f+K
# sobra hachurada no pe
p.append(f'<defs><pattern id="h" width="6" height="6" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
         f'<line x1="0" y1="0" x2="0" y2="6" stroke="#c6cbd1" stroke-width="1.6"/></pattern></defs>')
ys=X(y); hs=H-ys
p.append(f'<rect x="0" y="{ys:.2f}" width="{W:.2f}" height="{hs:.2f}" fill="url(#h)" stroke="#c6cbd1" stroke-width="0.8"/>')
# faixa de 4 mm na direita
xr=X(COL*PL+(COL-1)*K)
p.append(f'<rect x="{xr:.2f}" y="0" width="{W-xr:.2f}" height="{ys:.2f}" fill="url(#h)" stroke="none"/>')
# passadas
def circ(cx,cy,n):
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="8.2" fill="#c8362a"/>'
            f'<text x="{cx:.2f}" y="{cy+3.2:.2f}" font-size="9.5" font-weight="800" fill="#fff" text-anchor="middle">{n}</text>')
cortes=[]
yy=0
for i,f in enumerate(FILAS):
    yy+=f
    cortes.append(('h',X(yy),i+1))
    yy+=K
for i,f in enumerate(FILAS):
    pass
base=0; n=4
tops=[]
yy=0
for f in FILAS:
    tops.append((X(yy),X(yy+f))); yy+=f+K
for (y0,y1) in tops:
    for cx_ in (X(PL),X(2*PL+K)):
        cortes.append(('v',cx_,n,y0,y1)); n+=1
for c in cortes:
    if c[0]=='h':
        _,yv,num=c
        p.append(f'<line x1="0" y1="{yv:.2f}" x2="{W:.2f}" y2="{yv:.2f}" stroke="#c8362a" stroke-width="1.5" stroke-dasharray="5 3"/>')
        p.append(circ(W+14,yv,num))
    else:
        _,xv,num,y0,y1=c
        p.append(f'<line x1="{xv:.2f}" y1="{y0:.2f}" x2="{xv:.2f}" y2="{y1:.2f}" stroke="#c8362a" stroke-width="1.5" stroke-dasharray="5 3"/>')
        p.append(circ(xv,y0+13,num))
p.append(f'<text x="{W/2:.1f}" y="-5" font-size="9.5" font-weight="700" fill="#50565d" text-anchor="middle">1210 mm</text>')
p.append(f'<text x="-7" y="{H/2:.1f}" font-size="9.5" font-weight="700" fill="#50565d" text-anchor="middle" transform="rotate(-90 -7 {H/2:.1f})">2220 mm</text>')
p.append('</svg>')
svg='\n'.join(p)

LEG=[('#e3eefa','#2f6f9f','3 pç','400 &#215; 1000'),('#fdf3dc','#a8781a','6 pç','400 &#215; 600')]
leg=''.join(f'<span class="lg"><i style="background:{a};border-color:{b}"></i><b>{c}</b> {d}</span>' for a,b,c,d in LEG)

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
.card{{flex:none;width:112mm;border:.8pt solid #d8dbdf;border-radius:1.4mm;padding:3mm;display:flex;flex-direction:column}}
.ch{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2.4mm}}
.ch .t{{font-size:8.4pt;font-weight:800}} .ch .t span{{font-weight:400;color:#50565d}}
.ch .p{{font-size:8pt;font-weight:800;color:#c8362a}}
.dr{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}}
.dr svg{{max-height:100%;max-width:100%}}
.side{{flex:1;display:flex;flex-direction:column;gap:3.2mm;min-height:0}}
.bx{{border:.8pt solid #d8dbdf;border-radius:1.4mm;padding:2.8mm 3.4mm}}
.bx h2{{font-size:7.8pt;font-weight:800;letter-spacing:.04em;text-transform:uppercase;margin-bottom:2mm;color:#14171a}}
table{{width:100%;border-collapse:collapse;font-size:8.2pt}}
td{{padding:1.1mm 0;vertical-align:top}} td.v{{text-align:right;font-weight:700}}
td.n{{font-weight:800;color:#c8362a;width:14mm}} td.d{{color:#50565d}}
.ft{{margin-top:3mm;border-top:.5pt solid #d8dbdf;padding-top:2.2mm;display:flex;justify-content:space-between;align-items:flex-start;gap:6mm}}
.lgs{{display:flex;gap:5mm;flex-wrap:wrap}}
.lg{{font-size:7.4pt;display:flex;align-items:center;gap:1.4mm;color:#3a4046}}
.lg i{{width:3.2mm;height:3.2mm;border:1pt solid;display:inline-block;border-radius:.4mm}}
.nt{{font-size:7pt;color:#50565d;text-align:right;line-height:1.6}}
</style></head><body>
<div class="hd">
<div><h1>PLANO DE CORTE</h1>
<div class="sub">Benedito Paulino &middot; 51 pç de 400 &#215; 1000 e 102 pç de 400 &#215; 600 &middot; medidas em mm</div></div>
<div class="meta"><b>REF. 722.001.M00</b> &middot; PAINEL LONGO TECA 1200 &#215; 2200 &#215; 25 mm<br>
17 chapas &middot; 153 passadas de serra &middot; serra de 3 mm<br>
Medida real de produção <b>1210 &#215; 2220 mm</b></div></div>
<div class="row">
<div class="card">
<div class="ch"><div class="t">CHAPA 1 a 17 <span>&middot; todas iguais &middot; 9 peças &middot; aproveitamento 98,3%</span></div>
<div class="p">9 passadas</div></div>
<div class="dr">{svg}</div>
</div>
<div class="side">
<div class="bx"><h2>Ordem de execução</h2>
<table>
<tr><td class="n">1 a 3</td><td>Transversais<div class="d">a 1000, 600 e 600 mm, nessa ordem, soltando as três faixas</div></td></tr>
<tr><td class="n">4 a 9</td><td>Longitudinais<div class="d">a 400 e 803 mm dentro de cada faixa, soltando as três colunas</div></td></tr>
</table></div>
<div class="bx"><h2>Por chapa</h2>
<table>
<tr><td>Peças de 400 &#215; 1000 &#215; 25 mm</td><td class="v">3</td></tr>
<tr><td>Peças de 400 &#215; 600 &#215; 25 mm</td><td class="v">6</td></tr>
<tr><td>Passadas de serra</td><td class="v">9</td></tr>
</table></div>
<div class="bx"><h2>Pedido completo</h2>
<table>
<tr><td>Chapas</td><td class="v">17</td></tr>
<tr><td>Peças de 400 &#215; 1000 &#215; 25 mm</td><td class="v">51</td></tr>
<tr><td>Peças de 400 &#215; 600 &#215; 25 mm</td><td class="v">102</td></tr>
<tr><td>Passadas de serra</td><td class="v">153</td></tr>
</table></div>
</div></div>
<div class="ft"><div class="lgs">{leg}</div>
<div class="nt">Linha vermelha tracejada é passada de serra, numerada na <b>ordem de execução</b>.<br>
Área hachurada é sobra de 14 mm no pé e 4 mm na lateral.<br>
Aproveitamento de <b>98,3%</b>, porque 1000 + 600 + 600 fecha quase exato nos 2220 mm.</div></div>
</body></html>'''
io.open('corte.html','w',encoding='utf-8').write(html)
print('ok')
