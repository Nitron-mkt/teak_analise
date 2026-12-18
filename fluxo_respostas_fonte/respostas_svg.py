# -*- coding: utf-8 -*-
C = {
 'ini': ('#1f6f54', '#e3f2ec'), 'sla': ('#b0391f', '#fbe7e1'),
 'dec': ('#8a6a16', '#fbf2dc'), 'scr': ('#2f6f9f', '#e2eef7'),
 'mar': ('#9c3356', '#f9e3ea'), 'reg': ('#5d4b96', '#ece7f6'),
}

def cx(x, y, w, h, k, titulo, corpo='', rx=9, tag=''):
    tr, fl = C[k]
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fl}" stroke="{tr}" stroke-width="2.6"/>',
         f'<text x="{x+14}" y="{y+23}" font-size="13.2" font-weight="800" fill="{tr}">{titulo}</text>']
    if tag:
        o.append(f'<text x="{x+w-14}" y="{y+23}" font-size="10.6" font-weight="700" '
                 f'fill="{tr}" opacity=".62" text-anchor="end">{tag}</text>')
    yy = y + 42
    for ln in (corpo.split('\n') if corpo else []):
        b = ln.startswith('*')
        pw = ' font-weight="700"' if b else ''
        o.append(f'<text x="{x+14}" y="{yy}" font-size="11.4" fill="#2b3036"{pw}>{ln[1:] if b else ln}</text>')
        yy += 16.2
    return '\n'.join(o)

def seta(pts, label='', lx=0, ly=0, cor='#4a5058', dash=''):
    d = ' '.join(f'{"M" if i==0 else "L"}{p[0]},{p[1]}' for i, p in enumerate(pts))
    da = ' stroke-dasharray="%s"' % dash if dash else ''
    o = [f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="2.3" marker-end="url(#ar)"{da}/>']
    if label:
        o.append(f'<rect x="{lx-5}" y="{ly-11}" width="{len(label)*6.4+10}" height="16" rx="3" fill="#fff" opacity=".95"/>')
        o.append(f'<text x="{lx}" y="{ly}" font-size="10.6" font-weight="700" fill="{cor}">{label}</text>')
    return '\n'.join(o)

def quadro(x, y, w, h, titulo, linhas, cols, nota='', destaque=()):
    """linhas: lista de tuplas de texto. cols: lista de (offset_x, align)."""
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#fff" stroke="#d2d6da" stroke-width="1.6"/>',
         f'<text x="{x+14}" y="{y+22}" font-size="11.2" font-weight="800" fill="#14171a" '
         f'letter-spacing="1">{titulo}</text>',
         f'<line x1="{x+14}" y1="{y+30}" x2="{x+w-14}" y2="{y+30}" stroke="#e2e5e9" stroke-width="1.2"/>']
    yy = y + 48
    for i, ln in enumerate(linhas):
        forte = i in destaque
        for (ox, al), txt in zip(cols, ln):
            if txt == '': continue
            cab = ln is linhas[0] and txt.isupper()
            fs = 10.2 if cab else 11.0
            fill = '#6b7177' if cab else ('#14171a' if forte else '#2b3036')
            fw = '700' if (cab or forte) else '400'
            anc = f' text-anchor="{al}"' if al != 'start' else ''
            o.append(f'<text x="{x+ox}" y="{yy}" font-size="{fs}" font-weight="{fw}" fill="{fill}"{anc}>{txt}</text>')
        yy += 15.4 if (ln is linhas[0]) else 17.2
    if nota:
        o.append(f'<line x1="{x+14}" y1="{y+h-36}" x2="{x+w-14}" y2="{y+h-36}" stroke="#e2e5e9" stroke-width="1.2"/>')
        for j, nl in enumerate(nota.split('\n')):
            b = nl.startswith('*')
            o.append(f'<text x="{x+14}" y="{y+h-20+j*14}" font-size="10.0" '
                     f'font-weight="{"700" if b else "400"}" fill="#50565d">{nl[1:] if b else nl}</text>')
    return '\n'.join(o)

W, H = 1600, 1114
L, WB = 36, 742
R = 822
X = L + WB / 2

p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
     '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">'
     '<path d="M0,1 L9,5 L0,9 z" fill="#4a5058"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

# ---------------- coluna da esquerda, o laço ----------------
p.append(cx(L, 18, WB, 76, 'sla', 'UMA PERGUNTA CHEGA NO MEIO DO FLUXO',
  'Em qualquer estágio, Q, V ou F. Não é desvio, é o normal.\n'
  '*O mesmo lead pergunta preço 2,7 vezes e prazo 5,5 vezes.'))
p.append(seta([(X, 94), (X, 122)]))

p.append(cx(L, 122, WB, 76, 'dec', '1. IDENTIFIQUE A FAMÍLIA', '',  9, 'R1 a R16'))
p.append(cx(L, 122, WB, 76, 'dec', '1. IDENTIFIQUE A FAMÍLIA',
  'São dezesseis. Se veio anexo e o lead não escreveu nada, é o R15.',
  9, 'R1 a R16'))
p.append(seta([(X, 198), (X, 226)]))

p.append(cx(L, 226, WB, 86, 'dec', '2. A BASE RESPONDE?',
  'Prazo de produção, tributação e revenda não estão aqui.\n'
  '*Nesses, diga o que você sabe e chame o Marcelo.'))
p.append(seta([(X, 312), (X, 340)]))

p.append(cx(L, 340, WB, 86, 'scr', '3. DÊ O FATO',
  'O que está escrito no script, nada além.\n'
  '*Número que você não tem não vira estimativa.'))
p.append(seta([(X, 426), (X, 454)]))

p.append(cx(L, 454, WB, 86, 'ini', '4. DEVOLVA',
  'Toda resposta R termina com a pergunta que recoloca\n'
  '*a conversa no estágio onde ela estava.'))

# laco de volta ao topo
p.append(seta([(L + WB, 497), (L + WB + 26, 497), (L + WB + 26, 56), (L + WB + 4, 56)],
              '', 0, 0, '#8a6a16', '6 4'))
p.append(f'<text x="{L+WB+30}" y="285" font-size="10.4" font-weight="700" fill="#8a6a16" '
         f'transform="rotate(90 {L+WB+30} 285)" text-anchor="middle">E ACONTECE DE NOVO</text>')

p.append(cx(L, 570, WB, 62, 'reg', 'A REGRA DE OURO',
  '*Responda, e volte para onde estava.'))

FAM = [
 ('FAMÍLIA', 'SCRIPT', 'X POR LEAD'),
 ('Prazo de produção e entrega', 'sem fonte', '5,5'),
 ('Catálogo, foto e amostra', 'R6', '4,1'),
 ('Aplicação e uso', 'R4', '3,8'),
 ('Revenda e representação', 'R9', '3,8'),
 ('Frete e distância', 'R5', '3,1'),
 ('Preço e orçamento', 'R1', '2,7'),
 ('Pedido mínimo e quantidade', 'R7', '2,6'),
 ('Medida, espessura e chapa', 'R2', '2,5'),
 ('Espécie', 'R3', '2,3'),
 ('Endereço e loja', 'R10', '2,3'),
 ('Qualidade e certificação', 'R12', '1,8'),
 ('Estoque e pronta entrega', 'R11', '1,7'),
 ('Condição de pagamento', 'R16', '1,7'),
 ('Corte e usinagem', 'R8', '1,6'),
 ('Compensado, MDF e naval', 'R13', '1,1'),
]
p.append(quadro(L, 656, WB, 440, 'O QUE A REPETIÇÃO DIZ',
  FAM, [(14, 'start'), (WB - 170, 'end'), (WB - 20, 'end')],
  'Ninguém repete pergunta respondida. A última coluna mede\n'
  '*o que a Nina ainda não respondeu. Nota fiscal é o R14.', destaque=(1,)))

# ---------------- coluna da direita, o que foi medido ----------------
p.append(quadro(R, 18, WB, 150, 'DE ONDE VEM O LEAD',
  [('ORIGEM', 'LEADS', 'ABRE A CONVERSA COM'),
   ('Campanha', '131', 'a espécie que quer'),
   ('Fora da campanha', '87', 'o preço')],
  [(14, 'start'), (250, 'end'), (WB - 20, 'end')],
  'Dos 131 da campanha, 56 só mandaram o automático. Quem vem\n'
  '*de fora pergunta frete três vezes mais.'))

p.append(quadro(R, 184, WB, 206, 'A PRIMEIRA RESPOSTA É URGENTE',
  [('MOMENTO', 'REGRA', 'BASE'),
   ('Antes de responder', 'espere 60 s', '28,6% escrevem sozinhos'),
   ('Primeira resposta', 'até 1 hora', '56,4%, contra 26,9%'),
   ('Retomada', 'uma só', '1ª 48,5%, 2ª 15,4%, 3ª 0%'),
   ('Quando retomar', '2 a 4 dias', '38,1%, contra 29,3%')],
  [(14, 'start'), (250, 'end'), (WB - 20, 'end')],
  'A mediana de quem escreve sozinho nesses 60 segundos é de 25 s.'))

p.append(quadro(R, 406, WB, 196, 'A RETOMADA NÃO É',
  [('RETOMADA', 'FEITAS', 'RESPONDERAM', 'TAXA'),
   ('1ª', '101', '49', '48,5%'),
   ('2ª', '13', '2', '15,4%'),
   ('3ª', '6', '0', '0%'),
   ('4ª ou mais', '39', '3', '7,7%')],
  [(14, 'start'), (300, 'end'), (520, 'end'), (WB - 20, 'end')],
  '*Insistir não recupera lead. Queima o que a primeira abriu.',
  destaque=(1,)))

p.append(quadro(R, 618, WB, 212, 'E A JANELA CERTA',
  [('INTERVALO', 'FEITAS', 'TAXA'),
   ('12 a 24 horas', '58', '29,3%'),
   ('1 a 2 dias', '21', '33,3%'),
   ('2 a 4 dias', '42', '38,1%'),
   ('4 a 10 dias', '29', '34,5%'),
   ('mais de 10 dias', '9', '44,4%')],
  [(14, 'start'), (300, 'end'), (WB - 20, 'end')],
  'Retomar no dia seguinte é a pior janela de todas. Parece atenção\n'
  '*e lê como pressa. O último grupo tem base pequena.', destaque=(3,)))

p.append(cx(R, 846, WB, 108, 'sla', 'O BURACO',
  'Das 169 conversas paradas há mais de dois dias com a última\n'
  'palavra sendo nossa, 124 nunca receberam retomada nenhuma.\n'
  '*São 73,4%. Na taxa de 48,5% da primeira, cerca de 60 conversas\n'
  '*reabríveis estão paradas agora.'))

p.append(cx(R, 970, WB, 126, 'mar', 'A FAMÍLIA QUE AINDA NÃO TEM RESPOSTA',
  'Prazo de produção e de entrega depende do PCP e não está\n'
  'escrito em lugar nenhum. É a maior repetição da varredura,\n'
  '*5,5 vezes por lead, justamente porque nunca é respondida.\n'
  'Diga que entra em programação e que o Marcelo confirma.\n'
  '*Não invente número.'))

p.append('</svg>')
SVG = '\n'.join(p)
