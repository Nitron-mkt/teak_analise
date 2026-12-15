# -*- coding: utf-8 -*-
C = {
 'ini': ('#1f6f54', '#e3f2ec'), 'sla': ('#b0391f', '#fbe7e1'),
 'dec': ('#8a6a16', '#fbf2dc'), 'scr': ('#2f6f9f', '#e2eef7'),
 'mar': ('#9c3356', '#f9e3ea'), 'reg': ('#5d4b96', '#ece7f6'),
}

def cx(x, y, w, h, k, titulo, corpo='', rx=9):
    tr, fl = C[k]
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fl}" stroke="{tr}" stroke-width="2.6"/>',
         f'<text x="{x+14}" y="{y+22}" font-size="12.8" font-weight="800" fill="{tr}">{titulo}</text>']
    yy = y + 40
    for ln in (corpo.split('\n') if corpo else []):
        b = ln.startswith('*')
        pw = ' font-weight="700"' if b else ''
        o.append(f'<text x="{x+14}" y="{yy}" font-size="11.2" fill="#2b3036"{pw}>{ln[1:] if b else ln}</text>')
        yy += 15.8
    return '\n'.join(o)

def seta(pts, label='', lx=0, ly=0, cor='#4a5058', dash=''):
    d = ' '.join(f'{"M" if i==0 else "L"}{p[0]},{p[1]}' for i, p in enumerate(pts))
    da = ' stroke-dasharray="%s"' % dash if dash else ''
    o = [f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2.3" marker-end="url(#ar)"{da}/>']
    if label:
        o.append(f'<rect x="{lx-5}" y="{ly-11}" width="{len(label)*6.4+10}" height="16" rx="3" fill="#fff" opacity=".95"/>')
        o.append(f'<text x="{lx}" y="{ly}" font-size="10.6" font-weight="700" fill="{cor}">{label}</text>')
    return '\n'.join(o)

W, H = 1600, 1300
p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">'
     '<path d="M0,1 L9,5 L0,9 z" fill="#4a5058"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

p.append(cx(40, 30, 740, 76, 'ini', 'O LEAD CLICA NO VÍDEO DA CAMPANHA',
  'Meta ou Google Ads. Chega o automático "Olá! Posso ter mais\ninformações sobre isso?". Ele não escreveu isso, só clicou.'))
p.append(seta([(410, 106), (410, 140)]))

p.append(cx(40, 140, 740, 92, 'sla', 'ESPERE 60 SEGUNDOS ANTES DE RESPONDER',
  '*28,6% escrevem algo por conta própria, e a mediana é 25 segundos.\n55,7% escrevem em menos de 30 s. Responder no primeiro segundo\nfaz você perder o que ele ia dizer e mandar o script errado.'))
p.append(seta([(410, 232), (410, 266)]))

p.append(cx(40, 266, 740, 62, 'dec', 'ELE ESCREVEU ALGUMA COISA?', ''))
p.append(seta([(410, 328), (410, 362)], 'SIM', 422, 350))

p.append(cx(40, 362, 740, 86, 'reg', 'LEIA O QUE ELE ESCREVEU E CLASSIFIQUE',
  'Pode cair em mais de uma. Siga a ordem de prioridade abaixo,\nde cima para baixo, e use o primeiro que bater.\n*Uma pergunta só, sempre. Bloco único, sempre.'))
p.append(seta([(410, 448), (410, 482)]))

E = [
 ('E8', 'QUER REPRESENTAR OU REVENDER', '3 de 53', 'mar', 'Entregue ao Marcelo na hora.\nNão tente qualificar.'),
 ('E5', 'DIZ O QUE FABRICA', '7 de 53', 'scr', 'Já tem o segmento, que é o dado mais caro.\nPergunte o produto.'),
 ('E4', 'PRODUTO + PREÇO + MEDIDA', '4 de 53', 'scr', '*Confira a medida no catálogo antes.\nSe não existir, vá ao script de fora de linha.'),
 ('E3', 'PRODUTO + PREÇO', '4 de 53', 'scr', 'Não dê o preço ainda.\nPergunte o segmento.'),
 ('E7', 'PERGUNTA SOBRE CORTE', '4 de 53', 'scr', 'Responda na hora, R$ 3,50 por passada.\nPergunte o que ele vai fabricar.'),
 ('E6', 'PEDE CATÁLOGO', '5 de 53', 'scr', 'Mande o catálogo. Ele pediu.\nPergunte o produto junto.'),
 ('E2', 'PERGUNTA ONDE FICA', '6 de 53', 'scr', 'E2a pediu o endereço, dê o endereço e a retirada.\nE2b perguntou da loja, aí sim vire a falta dela em prova de fábrica.'),
 ('E1', 'DIZ SÓ O PRODUTO', '7 de 53', 'scr', 'Pergunte o segmento.'),
]
y = 482
for cod, tit, n, k, corpo in E:
    p.append(cx(40, y, 740, 68, k, f'{cod} · {tit}', corpo))
    p.append(f'<text x="762" y="{y+22}" font-size="10.6" text-anchor="end" fill="#7d838a">{n}</text>')
    y += 76
p.append(seta([(410, 328), (18, 328), (18, 1181), (390, 1181)], 'NÃO', 120, 322))
p.append(cx(390, 1150, 390, 62, 'scr', 'E9 · NADA APROVEITÁVEL · 6 de 53',
  'Use a abertura padrão de 498 caracteres.'))

R = 820
p.append(cx(R, 30, 740, 168, 'reg', 'AS TRÊS INFORMAÇÕES QUE LIBERAM O PREÇO',
  '*1. Qual é o produto\n*2. A quantidade\n*3. O segmento da empresa, ou consumo próprio\n\nSem as três o preço sai errado, porque são o segmento e o\nvolume que escolhem a tabela. Levante uma por mensagem.\nSe o lead ignorar duas vezes, passe a tabela cheia do perfil\ndele dizendo que é preço inicial.'))

p.append(cx(R, 214, 740, 134, 'mar', 'NUNCA, EM NENHUM DOS DEZ',
  'Citar venda avulsa. Painel pode, revestimento sai por m² e\nserrada por m³, e cada caso é do Marcelo.\nMandar catálogo, foto ou corte sem o lead pedir.\nPrometer preço sem ter as três informações.\nFazer duas perguntas na mesma mensagem.\n*Dizer que a teca tem acústica melhor que o compensado.'))

p.append(cx(R, 364, 740, 118, 'dec', 'SE A MEDIDA NÃO EXISTE',
  'Painel sai em 18, 25 e 30 mm. Não existe 15 nem 20 mm.\nEm revestimento, deck e assoalho são 20 mm e forro é 12 mm.\nDiga que não temos, diga rápido, e ofereça onde aquela\nespessura existe. Foi o que travou o Benedito por dois dias.'))

p.append(cx(R, 498, 740, 118, 'mar', 'SE PEDIR COMPENSADO, MDF OU NAVAL',
  'Não fabricamos. Diga na hora.\n*"Aqui a chapa é de madeira colada, régua a régua, sem lâmina\n*e sem miolo."\nJá veio duas vezes em uma semana pela campanha de painel.'))

p.append(cx(R, 632, 740, 134, 'mar', 'PASSE AO MARCELO ASSIM QUE IDENTIFICAR',
  'Rede de lojas para marcenaria\nMadeireira\nDistribuidor ou home center\nVolume que justifica uma ligação\n*Nesses quatro, passe mesmo sem o lead ter pedido preço.\nO resto a Nina conduz até o orçamento e até o pedido.'))

p.append(cx(R, 782, 740, 150, 'scr', 'DEPOIS DA ENTRADA, A SEQUÊNCIA',
  '1. Entrada, um dos dez scripts\n2. O que faltar das três informações, uma por mensagem\n3. O orçamento, no formato REFERÊNCIA, UN., QTD PCT.,\n   NOME DO PRODUTO e PREÇO\n4. O frete, só na proposta final e sem sigla no início\n*Pedido acima de R$ 2.500 nasce na tabela 111.'))

p.append(cx(R, 948, 740, 118, 'sla', 'O QUE MAIS PESA, MEDIDO',
  'Responder em até 1 h dá 56,4% de resposta e 14,9% de orçamento.\nAcima de 1 h cai para 42,9% e 6,2%. Acima de 24 h, 26,9%.\n*Lead que escreve algo converte 30,8% contra 5,3%.\nPor isso a pergunta da entrada nunca é de sim ou não.'))

p.append('</svg>')
svg = '\n'.join(p)
SVG = svg
