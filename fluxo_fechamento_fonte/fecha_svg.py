# -*- coding: utf-8 -*-
C = {
 'ini': ('#1f6f54', '#e3f2ec'), 'sla': ('#b0391f', '#fbe7e1'),
 'dec': ('#8a6a16', '#fbf2dc'), 'scr': ('#2f6f9f', '#e2eef7'),
 'mar': ('#9c3356', '#f9e3ea'), 'reg': ('#5d4b96', '#ece7f6'),
}

def cx(x, y, w, h, k, titulo, corpo='', rx=9, tag=''):
    tr, fl = C[k]
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fl}" stroke="{tr}" stroke-width="2.6"/>',
         f'<text x="{x+14}" y="{y+22}" font-size="12.8" font-weight="800" fill="{tr}">{titulo}</text>']
    if tag:
        o.append(f'<text x="{x+w-14}" y="{y+22}" font-size="10.4" font-weight="700" '
                 f'fill="{tr}" opacity=".62" text-anchor="end">{tag}</text>')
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

W, H = 1600, 1114
L, R, WB = 40, 820, 740
p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">'
     '<path d="M0,1 L9,5 L0,9 z" fill="#4a5058"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

X = L + WB / 2

# ---------------- coluna da esquerda, o caminho ----------------
p.append(cx(L, 20, WB, 66, 'ini', 'A ENTRADA JÁ SAIU',
  'Um dos nove scripts foi mandado. Agora começa a qualificação.'))
p.append(seta([(X, 86), (X, 112)]))

p.append(cx(L, 112, WB, 90, 'dec', 'LEVANTE AS TRÊS, UMA POR MENSAGEM', 'Q1 a Q3', 9, 'Q1 a Q3'))
p.append(cx(L, 112, WB, 90, 'dec', 'LEVANTE AS TRÊS, UMA POR MENSAGEM',
  '*1. O produto   2. A quantidade   3. O segmento\n'
  'Nunca duas perguntas na mesma frase. Segmento antes de\n'
  'volume, porque é o ramo que escolhe a tabela.', 9, 'Q1 a Q3'))
p.append(seta([(X, 202), (X, 228)]))

p.append(cx(L, 228, WB, 56, 'dec', 'O LEAD PEDIU PREÇO?',
  'Passar medida ou volume não é pedir preço. É informação.'))
p.append(seta([(X, 284), (X, 316)], 'NÃO', X + 12, 306))

p.append(cx(L, 316, WB, 74, 'scr', 'PERGUNTE O QUE ELE PAGA HOJE', '', 9, 'Q4'))
p.append(cx(L, 316, WB, 74, 'scr', 'PERGUNTE O QUE ELE PAGA HOJE',
  '"Hoje qual a média que você paga por [UNIDADE] com o seu\n'
  '*fornecedor atual?"  Peça uma vez. Se não vier, siga.', 9, 'Q4'))
p.append(seta([(X, 390), (X, 416)]))

p.append(cx(L, 416, WB, 74, 'reg', 'ENQUADRE A TABELA',
  'O segmento dá a faixa, o volume move ela. Pedido acima de\n'
  '*R$ 2.500 nasce na 111, e isso é enquadramento, não desconto.'))
p.append(seta([(X, 490), (X, 516)]))

p.append(cx(L, 516, WB, 74, 'scr', 'APRESENTE O PREÇO', '', 9, 'V1 ou V2'))
p.append(cx(L, 516, WB, 74, 'scr', 'APRESENTE O PREÇO',
  'Com as três informações, V1. Sem elas, V2 na tabela cheia,\n'
  '*dizendo que é preço inicial. Termine sempre numa pergunta.', 9, 'V1 ou V2'))
p.append(seta([(X, 590), (X, 616)]))

p.append(cx(L, 616, WB, 56, 'dec', 'ELE DISSE QUE FECHA?'))
p.append(seta([(X, 672), (X, 704)], 'SIM', X + 12, 694))

p.append(cx(L, 704, WB, 74, 'scr', 'MONTE A PROPOSTA', '', 9, 'F1'))
p.append(cx(L, 704, WB, 74, 'scr', 'MONTE A PROPOSTA',
  'Texto que anuncia num bloco, proposta em bloco próprio.\n'
  '*Cinco colunas só, mais corte, total e frete.', 9, 'F1'))
p.append(seta([(X, 778), (X, 804)]))

p.append(cx(L, 804, WB, 74, 'scr', 'O PEDIDO PARA APROVAÇÃO', '', 9, 'F2'))
p.append(cx(L, 804, WB, 74, 'scr', 'O PEDIDO PARA APROVAÇÃO',
  'Peça a conferência, a razão social com CNPJ e o endereço\n'
  '*completo com CEP, tudo na mesma mensagem.', 9, 'F2'))
p.append(seta([(X, 878), (X, 904)]))

p.append(cx(L, 904, WB, 74, 'ini', 'APROVOU, LANCE NO SANKHYA', '', 9, 'F3'))
p.append(cx(L, 904, WB, 74, 'ini', 'APROVOU, LANCE NO SANKHYA',
  'Pedido só existe de fato quando está lançado. Até lá, para o\n'
  '*cliente é pedido em processamento, nunca pedido confirmado.', 9, 'F3'))

# ramo do "esta caro", sai de ELE DISSE QUE FECHA e volta
p.append(cx(L, 1004, WB, 90, 'sla', 'SE ELE DISSER QUE ESTÁ CARO', '', 9, 'V4'))
p.append(cx(L, 1004, WB, 90, 'sla', 'SE ELE DISSER QUE ESTÁ CARO',
  'Não defenda o preço. Pergunte quanto ele paga hoje e tente,\n'
  '*nesta ordem, enquadrar a tabela, mudar medida ou espécie,\n'
  '*aumentar o volume. Só depois disso existe desconto, e é do Marcelo.', 9, 'V4'))
p.append(seta([(L, 644), (18, 644), (18, 1049), (L, 1049)], 'NÃO', 24, 712))

# ---------------- coluna da direita, as regras ----------------
p.append(cx(R, 20, WB, 134, 'reg', 'AS TRÊS QUE LIBERAM O PREÇO',
  '*1. Qual é o produto\n*2. A quantidade\n*3. O segmento da empresa, ou consumo próprio\n'
  'Uma por mensagem. Se o lead ignorar a mesma pergunta duas\n'
  'vezes, pare de perguntar e vá para V2. Na terceira ele some.'))

p.append(cx(R, 168, WB, 134, 'reg', 'ENQUADRE A TABELA',
  'Peça avulsa de consumidor final .................... 185\n'
  '*Pedido acima de R$ 2.500,00 ......................... 111\n'
  'Marcenaria ................................................... 111\n'
  'Revenda e madeireira .................................. 183\n'
  'Distribuidor, home center, 100 pç/mês ......... 182'))

p.append(cx(R, 316, WB, 118, 'mar', 'PARE E PASSE AO MARCELO',
  'Pedido de desconto ou condição fora de tabela\n'
  'Prazo de produção e de entrega, é do PCP\n'
  'Rede de lojas, madeireira, distribuidor ou home center\n'
  '*Preço não está nesta lista. Orçamento e pedido são seus.'))

p.append(cx(R, 448, WB, 150, 'scr', 'O QUE VAI NA PROPOSTA',
  'REFERÊNCIA; UN.; QTD PCT.; NOME DO PRODUTO; PREÇOS\n'
  'SERVIÇO DE CORTE, a R$ 3,50 por passada de serra\n'
  'VALOR TOTAL\n'
  'FRETE\n'
  '*Essas cinco colunas e mais nada. O resto da planilha é interno.'))

p.append(cx(R, 612, WB, 118, 'dec', 'O FRETE, SÓ NA PROPOSTA FINAL',
  'Durante a conversa não use sigla, diga "você retirando".\n'
  'Abaixo de R$ 2.500,00 .................. sempre FOB\n'
  'Até 200 km de Guarulhos ............. CIF possível\n'
  '*Acima de 200 km ........................... FOB. Nunca prometa cotação.'))

p.append(cx(R, 744, WB, 102, 'sla', 'O QUE AINDA FALTA NESTA BASE',
  'Condição de pagamento ............... não está escrita\n'
  'Prazo de produção e entrega ....... é do PCP\n'
  '*Enquanto não estiverem na base, não invente. Passe ao Marcelo.'))

p.append(cx(R, 860, WB, 118, 'scr', 'SE O LEAD SUMIR', '', 9, 'F4'))
p.append(cx(R, 860, WB, 118, 'scr', 'SE O LEAD SUMIR',
  'Uma retomada só, e ela não cobra, ela entrega.\n'
  '"Fiquei de te deixar a proposta e ela segue de pé. Se o que\n'
  'travou foi a medida ou o valor, me diz que eu vejo outra\n'
  '*alternativa aqui."  Toda pergunta de condição leva uma saída.', 9, 'F4'))

p.append(cx(R, 992, WB, 102, 'ini', 'O QUE MAIS PESA, MEDIDO',
  'Lead que escreve algo converte 30,8% contra 5,3%.\n'
  'Responder em até 1 h dá 56,4% de resposta e 14,9% de orçamento.\n'
  '*Catálogo mandado cedo derruba o orçamento de 13,0% para 5,9%.'))

p.append('</svg>')
SVG = '\n'.join(p)
