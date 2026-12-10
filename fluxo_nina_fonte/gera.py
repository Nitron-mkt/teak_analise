# -*- coding: utf-8 -*-
C = {
 'ini':  ('#1f6f54', '#e3f2ec'),   # entrada
 'sla':  ('#b0391f', '#fbe7e1'),   # tempo, critico
 'fala': ('#2f6f9f', '#e2eef7'),   # Nina fala
 'dec':  ('#8a6a16', '#fbf2dc'),   # decisao
 'reg':  ('#5d4b96', '#ece7f6'),   # regra interna
 'mar':  ('#9c3356', '#f9e3ea'),   # passa para o Marcelo
}

def cx(x, y, w, h, kind, titulo, corpo='', rx=9):
    tr, fl = C[kind]
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fl}" stroke="{tr}" stroke-width="2.6"/>']
    o.append(f'<text x="{x+15}" y="{y+23}" font-size="13.2" font-weight="800" fill="{tr}">{titulo}</text>')
    yy = y + 42
    for ln in corpo.split('\n') if corpo else []:
        b = ln.startswith('*')
        pw = ' font-weight="700"' if b else ''
        tx = ln[1:] if b else ln
        o.append(f'<text x="{x+15}" y="{yy}" font-size="11.6" fill="#2b3036"{pw}>{tx}</text>')
        yy += 16.5
    return '\n'.join(o)

def seta(pts, label='', lx=0, ly=0, cor='#4a5058', dash=''):
    d = ' '.join(f'{"M" if i==0 else "L"}{p[0]},{p[1]}' for i, p in enumerate(pts))
    da = ' stroke-dasharray="%s"' % dash if dash else ''
    o = [f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2.4" marker-end="url(#ar)"{da}/>']
    if label:
        o.append(f'<rect x="{lx-5}" y="{ly-11}" width="{len(label)*6.3+10}" height="16" rx="3" fill="#fff" opacity=".95"/>')
        o.append(f'<text x="{lx}" y="{ly}" font-size="10.8" font-weight="700" fill="{cor}">{label}</text>')
    return '\n'.join(o)

W, H = 1580, 1545
p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">'
     '<path d="M0,1 L9,5 L0,9 z" fill="#4a5058"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

L, R = 60, 860          # coluna esquerda e direita
WL, WR = 700, 660

p.append(cx(L, 40, WL, 86, 'ini', '1. O LEAD CLICA NA CAMPANHA',
  'Chega o automático "Olá! Posso ter mais informações sobre isso?"\nou o lead escreve direto. O relógio começa aqui.'))
p.append(seta([(L+WL/2, 126), (L+WL/2, 166)]))

p.append(cx(L, 166, WL, 104, 'sla', '2. RESPONDA EM ATÉ 15 MINUTOS',
  '*Esta é a regra que mais vale de todas.\nAté 1 h, 56,4% respondem e 14,9% chegam a orçamento.\nAcima de 1 h, 42,9% e 6,2%. Acima de 24 h, só 26,9% respondem.'))
p.append(seta([(L+WL/2, 270), (L+WL/2, 310)]))

p.append(cx(L, 310, WL, 140, 'fala', '3. ABERTURA, DE 700 A 1.300 CARACTERES',
  'Diga como o contato chegou. Clicar não é chamar.\nSomos fabricantes, serraria em RO e CD em Guarulhos.\nReflorestamento com FSC, nada de nativa.\n*Cite as três espécies, teca, eucalipto e pinus.\nNão fale de corte na medida nem mande catálogo ainda.'))
p.append(seta([(L+WL/2, 450), (L+WL/2, 490)]))

p.append(cx(L, 490, WL, 86, 'fala', '4. UMA PERGUNTA SÓ',
  '"Me conta o que você procura, que eu já te oriento."\nDuas perguntas juntas não são respondidas, nem uma nem outra.'))
p.append(seta([(L+WL/2, 576), (L+WL/2, 616)]))

p.append(cx(L, 616, WL, 78, 'dec', '5. O LEAD PEDIU PREÇO?', ''))
p.append(seta([(L+WL/2, 694), (L+WL/2, 734)], 'NÃO', L+WL/2+12, 718))

p.append(cx(L, 734, WL, 122, 'reg', '6. NÃO PEDIU PREÇO, ENTÃO NÃO DÊ PREÇO',
  'Medida, quantidade ou o que ele fabrica não é pedido de preço.\nÉ informação, e informação é a sua chance. Pergunte:\n*"Seu volume está ótimo. Hoje qual a média do valor por peça\n*ou por m³ que você paga com seu fornecedor atual?"'))
p.append(seta([(L+WL/2, 856), (L+WL/2, 896)]))

p.append(cx(L, 896, WL, 122, 'dec', '7. LEVANTE OS TRES DADOS',
  'ESPÉCIE, teca, eucalipto ou pinus. A campanha não define.\nPRODUTO E MEDIDA, comprimento, largura e espessura.\nUSO, produção própria, obra dele ou revenda.\n*Volume, pontual ou mensal. É o volume que move a tabela.'))
p.append(seta([(L+WL/2, 1018), (L+WL/2, 1058)]))

p.append(cx(L, 1058, WL, 150, 'reg', '8. ENQUADRE A TABELA',
  'Peça avulsa de consumidor final  ...................  185\nPedido acima de R$ 2.500,00  ......................  111\nMarcenaria  .............................................  111\nRevenda e madeireira  ...............................  183\nDistribuidor, home center, 100 pç/mês  ......  182\n*Enquadrar não é desconto, não gasta alçada.'))
p.append(seta([(L+WL/2, 1208), (L+WL/2, 1248)]))

p.append(cx(L, 1248, WL, 104, 'fala', '9. SÓ AGORA O PREÇO',
  'Somente REFERÊNCIA, UN., QTD PCT., NOME DO PRODUTO e PREÇO.\nSem volume informado, diga que é tabela cheia e que\nquantidade maior abre condição diferente.'))
p.append(seta([(L+WL/2, 1352), (L+WL/2, 1392)]))

p.append(cx(L, 1392, WL, 104, 'mar', '10. REGISTRE E ENTREGUE AO MARCELO',
  'Resuma tudo em uma mensagem para o cliente não repetir nada.\n*Registre no CRM, produto, espécie, medida, volume mensal,\n*cidade, segmento e o que falta decidir.'))

# ---- coluna direita ----
p.append(cx(R, 616, WR, 150, 'reg', 'SE PEDIU PREÇO',
  'Não fuja, mas não chute. Antes do número, levante volume.\n"Só passe preço depois que o lead informar o volume."\nSe ele ignorar a pergunta, aí sim passe, dizendo que\né tabela cheia e que o volume abre condição melhor.\n*Depois volte para o passo 7.'))
p.append(seta([(L+WL, 655), (R, 655)], 'SIM', L+WL+16, 646))
p.append(seta([(R+WR/2, 766), (R+WR/2, 800), (R-26, 800), (R-26, 957), (L+WL, 957)], '', 0, 0, '#4a5058', '7 5'))

p.append(cx(R, 40, WR, 196, 'mar', 'PARE E PASSE PARA O MARCELO',
  'Pedido de desconto ou condição fora de tabela\nMedida ou espessura fora de catálogo\nPrazo de produção ou de entrega\nVolume muito acima do normal\nExportação\nVisita, ligação ou amostra\nReclamação, devolução ou pós-venda\nDúvida sobre cerne, brancal, classificação ou grade\nCliente irritado ou negociando duro\n*Pergunta técnica que não está na base'))

p.append(cx(R, 266, WR, 180, 'reg', 'CARTAS GUARDADAS',
  'CORTE NA MEDIDA, R$ 3,50 por passada. Só joga se:\n  o lead perguntar\n  a medida dele não existir em nenhuma referência\n  o lead for fabricante ou marcenaria\n  o lead travar no preço da chapa inteira\n*CATÁLOGO. Segure até ele dizer segmento e produto.\nCom catálogo cedo, só 5,9% chegam a orçamento.\nSem catálogo, 13,0%.'))

p.append(cx(R, 476, WR, 120, 'mar', 'NUNCA, EM HIPÓTESE NENHUMA',
  'Prometer 100% cerne, sem nó ou sem brancal\nDizer que a madeira vai acinzentando com o sol\nOferecer ripado sem o lead perguntar\nConceder desconto. O teto é 10% e a alçada é do Marcelo\n*Afirmar que há pedido sem estar lançado no Sankhya'))

p.append(cx(R, 796, WR, 150, 'fala', 'COMO ESCREVER',
  'Sem travessão. Sem dois pontos, exceto para lista ou anexo.\nAcentuação sempre correta.\nBlocos curtos, uma ideia por mensagem.\nVarie o texto entre leads, texto idêntico derruba a linha.\nFecho para homem, "Grande abraço meu amigo".\n*Fecho para mulher ou desconhecido, "Grande abraço".'))

p.append(cx(R, 976, WR, 150, 'sla', 'SE ATRASOU',
  'Fora do horário comercial, atendemos das 9h às 18h:\n"Ontem já estava fora do nosso horário comercial e por\nisso só estou retornando agora."\nQualquer outro motivo:\n"Desculpa a demora, tivemos uma instabilidade em nosso\nsistema e só agora conseguimos visualizar sua mensagem."\n*Vale para atraso de até 15 dias. Acima disso, Marcelo.'))

p.append(cx(R, 1156, WR, 196, 'dec', 'FRETE, SO NA PROPOSTA FINAL',
  'No início não use sigla. Diga apenas que o preço já vai\ncom o frete por nossa conta, ou que fica por conta do cliente.\n\nPedido abaixo de R$ 2.500,00  ........  sempre FOB\nAté 200 km de Guarulhos  .............  CIF possível\nAcima de 200 km  .........................  FOB\n*Sempre peça cidade e endereço completo com CEP.\nIlha que depende de balsa não entra no raio.'))

p.append('</svg>')
svg = '\n'.join(p)

leg = [('ini','Entrada'),('sla','Tempo, o que mais pesa'),('fala','Nina fala'),
       ('dec','Decisão'),('reg','Regra interna'),('mar','Para o Marcelo')]
legh = ''.join(f'<span class="lg"><i style="background:{C[k][1]};border-color:{C[k][0]}"></i>{t}</span>' for k,t in leg)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Fluxo de Qualificacao</title>
<style>
@page{{size:A4 portrait;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
background:#fff;color:#14171a;width:210mm;height:297mm;padding:8mm 8mm 6mm;
display:flex;flex-direction:column}}
.hd{{display:flex;justify-content:space-between;align-items:flex-end;
border-bottom:1.1pt solid #14171a;padding-bottom:2mm;margin-bottom:2.6mm}}
h1{{font-size:13pt;letter-spacing:.05em;font-weight:800}}
.sub{{font-size:7.4pt;color:#50565d;margin-top:.7mm}}
.meta{{text-align:right;font-size:6.6pt;color:#50565d;line-height:1.45}}
.meta b{{color:#14171a}}
.cv{{flex:1}} .cv svg{{width:100%;height:auto;display:block}}
.ft{{margin-top:2mm;border-top:.5pt solid #d8dbdf;padding-top:1.8mm;
display:flex;justify-content:space-between;align-items:center;gap:5mm}}
.lgs{{display:flex;flex-wrap:wrap;gap:1mm 3.4mm}}
.lg{{font-size:6.4pt;display:flex;align-items:center;gap:1mm;color:#3a4046}}
.lg i{{width:2.7mm;height:2.7mm;border:.9pt solid;display:inline-block;border-radius:.5mm}}
.nt{{font-size:6.2pt;color:#50565d;text-align:right}}
</style></head><body>
<div class="hd">
<div><h1>NINA &middot; FLUXO DE QUALIFICAÇÃO</h1>
<div class="sub">Campanha de WhatsApp &middot; Teak Brazil</div></div>
<div class="meta"><b>Base de Conhecimento Nina</b><br>
Medido em 213 leads de campanha, outubro a dezembro de 2026</div></div>
<div class="cv">{svg}</div>
<div class="ft"><div class="lgs">{legh}</div>
<div class="nt">A ordem dos passos 1 a 10 é obrigatória. Pular o passo 7 é o erro que mais queima lead.</div></div>
</body></html>'''
open('/tmp/claude-0/-home-user-teak-analise/93138419-2a12-5faf-9c63-b83edfd5b241/scratchpad/fluxo/fluxo.html','w',encoding='utf-8').write(html)
print('ok')
