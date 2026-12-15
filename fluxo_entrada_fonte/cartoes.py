# -*- coding: utf-8 -*-
"""Monta paginas A4 paisagem com cartoes de script. Reutilizado pelos dois PDFs."""
import html as _h

PAL = {
 'ini': ('#1f6f54', '#e3f2ec'), 'sla': ('#b0391f', '#fbe7e1'),
 'dec': ('#8a6a16', '#fbf2dc'), 'scr': ('#2f6f9f', '#e2eef7'),
 'mar': ('#9c3356', '#f9e3ea'), 'reg': ('#5d4b96', '#ece7f6'),
}

def _rich(t):
    """**negrito** e escapa o resto."""
    partes = t.split('**')
    saida = []
    for i, pe in enumerate(partes):
        e = _h.escape(pe)
        saida.append(f'<b>{e}</b>' if i % 2 else e)
    return ''.join(saida)

def cartao(cor, codigo, titulo, marca, falas, nota=''):
    tr, fl = PAL[cor]
    fal = ''.join(f'<p>{_rich(x)}</p>' for x in falas)
    mk = f'<span class="mk">{_h.escape(marca)}</span>' if marca else ''
    nt = f'<div class="nt2">{_rich(nota)}</div>' if nota else ''
    return (f'<div class="cd" style="border-color:{tr}">'
            f'<div class="ch" style="background:{fl};color:{tr}">'
            f'<span class="cc">{_h.escape(codigo)}</span>'
            f'<span class="ct">{_h.escape(titulo)}</span>{mk}</div>'
            f'<div class="cb"><div class="fa" style="border-left-color:{tr}">{fal}</div>{nt}</div></div>')

CSS = '''
@page{size:A4 landscape;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:#fff;color:#14171a}
.pg{width:297mm;height:210mm;padding:7mm 8mm 5mm;display:flex;flex-direction:column;
overflow:hidden;page-break-after:always;background:#fff}
.pg:last-child{page-break-after:auto}
.hd{display:flex;justify-content:space-between;align-items:flex-end;
border-bottom:1.1pt solid #14171a;padding-bottom:2mm;margin-bottom:2.6mm}
h1{font-size:13.5pt;letter-spacing:.05em;font-weight:800}
.sub{font-size:7.6pt;color:#50565d;margin-top:.7mm}
.meta{text-align:right;font-size:6.8pt;color:#50565d;line-height:1.45}
.meta b{color:#14171a}
.cv{flex:1;min-height:0}
.cv svg{width:100%;height:100%;display:block}
.gr{flex:1;min-height:0;display:grid;gap:2.6mm;grid-template-columns:repeat(3,1fr)}
.gr4{grid-template-columns:repeat(4,1fr);gap:2.2mm}
.gr4 .ch{padding:1.1mm 1.6mm;gap:1.1mm}
.gr4 .cc{font-size:6.9pt} .gr4 .ct{font-size:6.0pt} .gr4 .mk{font-size:5.2pt}
.gr4 .cb{padding:1.3mm 1.6mm 1.5mm;gap:1.1mm}
.gr4 .fa{padding-left:1.6mm} .gr4 .fa p{font-size:6.0pt;line-height:1.38}
.gr4 .nt2{font-size:5.6pt;line-height:1.34}
.cd{border:1.1pt solid;border-radius:1.4mm;overflow:hidden;display:flex;
flex-direction:column;min-height:0}
.ch{padding:1.3mm 2mm;display:flex;align-items:baseline;gap:1.4mm;flex:none}
.cc{font-size:7.4pt;font-weight:800;letter-spacing:.02em;flex:none}
.ct{font-size:6.6pt;font-weight:700;text-transform:uppercase;letter-spacing:.02em;
line-height:1.2}
.mk{margin-left:auto;font-size:5.8pt;font-weight:700;opacity:.65;flex:none;
white-space:nowrap}
.cb{padding:1.6mm 2mm 1.8mm;flex:1;min-height:0;display:flex;flex-direction:column;
gap:1.4mm}
.fa{border-left:1.1pt solid;padding-left:2mm;flex:none}
.fa p{font-size:6.6pt;line-height:1.42;color:#23272c}
.fa p+p{margin-top:1.1mm}
.nt2{font-size:6.1pt;line-height:1.38;color:#50565d;border-top:.5pt solid #e2e5e9;
padding-top:1.2mm;margin-top:auto}
.nt2 b{color:#23272c}
.ft{margin-top:2mm;border-top:.5pt solid #d8dbdf;padding-top:1.8mm;
display:flex;justify-content:space-between;align-items:center;gap:5mm}
.lgs{display:flex;flex-wrap:wrap;gap:1mm 3.6mm}
.lg{font-size:6.6pt;display:flex;align-items:center;gap:1mm;color:#3a4046}
.lg i{width:2.8mm;height:2.8mm;border:.9pt solid;display:inline-block;border-radius:.5mm}
.nt{font-size:6.4pt;color:#50565d;text-align:right}
'''

def pagina(titulo, sub, meta, miolo, rodape_esq, rodape_dir):
    return (f'<div class="pg"><div class="hd"><div><h1>{titulo}</h1>'
            f'<div class="sub">{sub}</div></div><div class="meta">{meta}</div></div>'
            f'{miolo}'
            f'<div class="ft"><div class="lgs">{rodape_esq}</div>'
            f'<div class="nt">{rodape_dir}</div></div></div>')

def legenda(itens):
    return ''.join(f'<span class="lg"><i style="background:{PAL[k][1]};'
                   f'border-color:{PAL[k][0]}"></i>{t}</span>' for k, t in itens)

def doc(titulo_aba, paginas):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<title>{titulo_aba}</title><style>{CSS}</style></head><body>'
            + ''.join(paginas) + '</body></html>')
