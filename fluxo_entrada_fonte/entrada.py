# -*- coding: utf-8 -*-
import sys, io
sys.path.insert(0, '.')
from cartoes import cartao, pagina, legenda, doc
from fluxo_svg import SVG

LEG = legenda([('ini','Entrada'),('sla','Tempo e dados'),('dec','Decisão'),
               ('scr','Script da Nina'),('reg','Regra interna'),('mar','Limite ou passagem')])
META = ('<b>Base de Conhecimento Nina</b><br>Medido em 20.216 mensagens, '
        '276 leads de campanha e 53 que escreveram por conta própria')

P1 = pagina('NINA &middot; FLUXO DE ENTRADA',
            'O que fazer nos primeiros 60 segundos depois do clique na campanha',
            META, f'<div class="cv">{SVG}</div>', LEG,
            'A ordem dos dez scripts é de prioridade. Quando o lead cai em mais de um, vale o de cima.')

S = [
 ('scr','E1','O lead diz só o produto','7 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. [PRODUTO] é com a gente sim.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP. Toda a nossa madeira é de reflorestamento, com certificação FSC.',
   '[PRODUTO] sai nas espessuras de [ESPESSURAS] e é vendido por [UNIDADE].',
   'Esse material é para a sua empresa ou para um projeto pessoal?'],
  '**[UNIDADE].** Painel sai por peça, deck, assoalho e forro por m², madeira serrada por m³.'),

 ('mar','E2a','Ele pergunta o endereço','onde fica?',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil, obrigada por entrar em contato conosco.',
   'Nosso centro de distribuição está localizado na Rua Urucuí, 600, Cidade Aracília, Guarulhos - SP, CEP 07250-150. Você tem a opção de vir retirar conosco ou o despacho via transportadora.',
   'Todo o material é produzido em nossa serraria em Ouro Preto do Oeste - RO.',
   'Produzimos painéis colados de madeira nas espécies teca, eucalipto e pinus. A linha de teca conta também com a produção de deck, assoalho, forro e madeira serrada.',
   'Qual produto está buscando hoje?'],
  '**Aqui não se fala em loja.** Ele perguntou o endereço, não se temos loja. Responder o que não foi perguntado soa a defesa.'),

 ('mar','E2b','Ele pergunta da loja','tem loja?',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil.',
   'Loja aberta ao público nós não temos, porque somos fabricantes. A serraria fica em Ouro Preto do Oeste - RO e o centro de distribuição em Guarulhos - SP, que é de onde sai todo o material e onde você pode retirar ou agendar uma visita.',
   'Produzimos painéis colados de madeira nas espécies teca, eucalipto e pinus. A linha de teca conta também com a produção de deck, assoalho, forro e madeira serrada.',
   'Qual produto está buscando hoje?'],
  '**Só aqui se fala em não ter loja**, e vira prova de fábrica. Dos seis que perguntaram onde ficamos, nenhum avançou com o "não temos loja" seco.'),

 ('scr','E3','Produto mais preço','4 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Consigo te passar o valor sim.',
   'Só preciso de duas informações antes, porque [PRODUTO] tem faixas de preço diferentes conforme o perfil de quem compra e a quantidade. Mandando um número solto, corro o risco de te passar o mais caro sem necessidade.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP.',
   'Começando pela primeira, esse material é para a sua empresa ou para um projeto pessoal?'],
  '**Não dê o preço aqui.** Promessa de preço prende o lead. Número solto queima a conversa.'),

 ('scr','E4','Produto, preço e medida juntos','4 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Essa medida é de linha, tenho ela sim.',
   '[REFERÊNCIA E MEDIDA] é um dos nossos padrões e está em estoque aqui no centro de distribuição em Guarulhos - SP, pronta entrega.',
   'Para fechar o valor certo preciso de mais duas informações, porque o preço muda conforme o perfil de quem compra e a quantidade.',
   'Começando pela primeira, é para a sua empresa ou para um projeto pessoal?'],
  '**Trava obrigatória.** Confira a medida no catálogo antes. Painel sai em 18, 25 e 30 mm. Não existe 15 nem 20. Se não existir, vá ao script de fora de linha.'),

 ('scr','E5','O lead diz o que fabrica','7 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Saber o que você produz já me ajuda a te indicar o material certo.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP. Toda a nossa madeira é de reflorestamento, com certificação FSC.',
   'Produzimos painéis colados de madeira nas espécies teca, eucalipto e pinus. A linha de teca conta também com a produção de deck, assoalho, forro e madeira serrada.',
   'Qual desses entra na sua produção?'],
  '**É o lead mais valioso da entrada.** Ele entrega o segmento de graça, que é o dado mais difícil de arrancar e o que escolhe a tabela.'),

 ('scr','E6','Pede catálogo','5 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Já te mando o catálogo.',
   '[CATÁLOGO, em bloco próprio]',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP.',
   'Para eu adiantar a parte que te interessa em vez de você procurar no meio de tudo, qual produto está buscando hoje?'],
  'Exceção da regra das cartas guardadas. Catálogo cedo derruba o orçamento de **13,0% para 5,9%**, mas o lead pediu, e negar pedido direto é pior.'),

 ('scr','E7','Pergunta sobre corte','4 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Fazemos os dois, vendemos a chapa inteira e cortamos na medida. O corte fica em R$ 3,50 por passada de serra.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP. Produzimos painéis colados em teca, eucalipto e pinus, e em teca também deck, assoalho, forro e madeira serrada.',
   'Me conta o que você vai fabricar, que eu já te indico a medida que menos desperdiça.'],
  '**R$ 3,50 por passada de serra**, e vale para todos. Passadas são as peças mais os retângulos de sobra, menos um, por chapa.'),

 ('mar','E8','Quer representar ou revender','3 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Obrigada pelo interesse.',
   'Representação e revenda são assunto do Marcelo, do comercial, que cuida dessa parte pessoalmente. Já estou passando o seu contato para ele.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP.',
   'Para ele já te procurar sabendo do que se trata, me conta qual é a sua região e o que você atende hoje.'],
  'Gatilho de porte. **Não tente qualificar, entregue na hora.**'),

 ('ini','E9','Nada aproveitável, a abertura padrão','6 de 53',
  ['Olá, tudo bem? Aqui é a Nina, do autoatendimento da Teak Brazil. Vi que você clicou no nosso anúncio e já vim te atender.',
   'Somos fabricantes, com serraria própria em Ouro Preto do Oeste - RO e centro de distribuição em Guarulhos - SP. Toda a nossa madeira é de reflorestamento, com certificação FSC.',
   'Produzimos painéis colados de madeira nas espécies teca, eucalipto e pinus. A linha de teca conta também com a produção de deck, assoalho, forro e madeira serrada.',
   'Qual produto está buscando hoje?'],
  '**498 caracteres, um bloco, uma pergunta.** Só para quem mandou saudação sem conteúdo, ou só o automático. Nos outros 47 casos o lead já deu assunto, e aí vale o script dele.'),

 ('sla','R1','A regra dos 60 segundos','por que esperar',
  ['28,6% dos leads escrevem algo por conta própria antes de você responder, e a mediana é de 25 segundos.',
   '55,7% escrevem em menos de 30 segundos, ou seja, antes de qualquer automação reagir.'],
  'Responder no primeiro segundo faz você perder o que ele ia dizer e **mandar o script errado.** Espere, leia, e só então escolha.'),

 ('reg','R2','As três que liberam o preço','antes de qualquer número',
  ['1. Qual é o produto',
   '2. A quantidade',
   '3. O segmento da empresa, ou consumo próprio'],
  'Uma por mensagem, nunca duas na mesma frase. Sem as três o preço sai errado, porque são o segmento e o volume que escolhem a tabela. **Nenhum dos dez scripts passa preço.**'),
]

LEG_S = legenda([('scr','Script de entrada'),('mar','Cuidado ou passagem'),
                 ('ini','Abertura padrão'),('sla','Tempo e dados'),('reg','Regra interna')])

P2 = pagina('NINA &middot; OS DEZ SCRIPTS DE ENTRADA',
            'Texto para copiar e colar. Todos em bloco único, todos terminam em uma pergunta só',
            META,
            '<div class="gr gr4">' + ''.join(cartao(*c) for c in S) + '</div>',
            LEG_S,
            'Nunca cite venda avulsa na entrada. Nunca mande catálogo, foto ou corte sem o lead pedir.')

io.open('entrada.html','w',encoding='utf-8').write(doc('Fluxo e scripts de entrada',[P1,P2]))
print('ok')
