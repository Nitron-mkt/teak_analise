# -*- coding: utf-8 -*-
import sys, io
sys.path.insert(0, '.')
from cartoes import cartao, pagina, legenda, doc
from fecha_svg import SVG

META = ('<b>Base de Conhecimento Nina</b><br>Seção 17 &middot; '
        'Da qualificação ao pedido na mão do lead para aprovar')
LEG1 = legenda([('ini','Entrada e fecho'),('sla','Atenção'),('dec','Decisão'),
                ('scr','Script da Nina'),('reg','Regra interna'),('mar','Passa ao Marcelo')])
LEG2 = legenda([('dec','Qualificação, fase Q'),('scr','Valor, fase V'),
                ('ini','Fechamento, fase F'),('mar','Passa ao Marcelo'),('sla','Alerta')])

P1 = pagina('NINA &middot; FLUXO DE FECHAMENTO',
            'Depois que a entrada saiu. Da qualificação ao pedido aprovado',
            META, f'<div class="cv">{SVG}</div>', LEG1,
            'Montar orçamento e fechar pedido é da Nina. O Marcelo entra por porte e por risco, nunca por preço.')

A = [
 ('dec','Q1','Falta o segmento','',
  ['Perfeito, [PRODUTO] é com a gente sim.',
   'Antes de te passar valor, esse material é para a sua empresa ou para um projeto seu?'],
  'Se ele disser empresa, **não pergunte o volume ainda.** Pergunte o ramo, porque é o ramo que escolhe a tabela. "Legal! Qual é o ramo de atuação da sua empresa?"'),

 ('dec','Q2','Falta a quantidade','',
  ['[RAMO] trabalha bastante com [PRODUTO], faz todo sentido.',
   'Para eu fechar o valor certo, qual quantidade você está pensando, de uma vez só ou por mês?'],
  '**"De uma vez só ou por mês" é de propósito.** Recorrência move a tabela tanto quanto volume. Madeireira com 100 peças por mês compra como distribuidor, na 182.'),

 ('dec','Q3','Falta o produto, ele não sabe o que quer','',
  ['Sem problema, isso eu te ajudo a definir.',
   'Me conta o que você vai fabricar com a madeira, que eu já te indico a linha e a medida que menos desperdiça.'],
  'Quem conta o que fabrica entrega produto, medida e aplicação de uma vez. É a pergunta mais barata da conversa.'),

 ('dec','Q4','Achar o alvo, antes do preço','',
  ['[QUANTIDADE] é um volume bom, dá para trabalhar bem com ele.',
   'Hoje qual a média que você paga por [UNIDADE] com o seu fornecedor atual?'],
  'Esse número define até onde dá para ir e qual margem dá para preservar. **Peça uma vez.** Se ele não responder, siga para V2 e não insista.'),

 ('dec','Q5','Ele exige preço antes de dar qualquer coisa','',
  ['Te passo o preço sim.',
   'Se você tiver um alvo de valor por [UNIDADE] para me dizer, melhor ainda. Quero ser assertiva e não te mandar qualquer número, tem que ser o valor que fecha aí para você.'],
  'Não recuse e não enrole. **Prometa o preço e peça o alvo junto**, na mesma mensagem.'),

 ('mar','Q6','Ele ignorou a mesma pergunta duas vezes','',
  ['Pare de perguntar e vá para V2, com a tabela cheia do perfil dele.'],
  '**Duas é o limite.** Na terceira o lead some. Insistir na mesma pergunta custa mais que passar um preço inicial.'),

 ('scr','V1','O preço, com as três informações','',
  ['Fechado, [SEGMENTO] com [QUANTIDADE] eu consigo te atender bem.',
   'REFERÊNCIA; UN.; QTD PCT.; NOME DO PRODUTO; PREÇOS',
   '[BLOCO DE PREÇO]',
   'Esse valor é para retirada aqui no nosso CD em Guarulhos - SP. Fecha com o que você tinha em mente?'],
  '**A pergunta do fim é obrigatória.** Preço sem pergunta no fim é preço que o lead lê e não responde.'),

 ('scr','V2','O preço, sem as três informações','',
  ['Vou te adiantar o valor para você já ter o número na mão.',
   '[BLOCO DE PREÇO]',
   'Esse é o preço inicial, considerando compra pontual. Me passando a quantidade que você precisa, consigo avaliar uma condição melhor.'],
  '**"Preço inicial" tem que estar escrito.** É o que deixa espaço para enquadrar na tabela certa depois sem parecer que o preço mudou de dono.'),

 ('scr','V3','O volume não chega ao mínimo','',
  ['Consigo sim, só te adianto uma coisa para não te surpreender depois.',
   'Painel a gente fecha a partir de uns R$ 2.500 por pedido, e você pode compor esse valor misturando referências, não precisa ser tudo igual.',
   'Com [QUANTIDADE] a gente ainda não chega lá. Quer que eu monte uma combinação que feche o mínimo?'],
  'Revestimento são 10 m² por referência, em pacote de 10 m². Serrada é 1 fardo por espessura e comprimento. **Informe cedo**, mínimo descoberto depois derruba o pedido inteiro.'),
]

B = [
 ('scr','V4','Ele disse que está caro','',
  ['Entendo.',
   'Qual a média que você paga hoje por [UNIDADE]?'],
  '**Não defenda o preço, pergunte.** Com o número dele na mão as saídas são três, nesta ordem. '
  '**1.** Enquadrar na tabela certa, porque pedido acima de R$ 2.500 nasce na 111 e isso é enquadramento, não desconto. '
  '**2.** Mudar a medida ou a espécie, porque eucalipto e pinus custam bem menos que teca. '
  '**3.** Aumentar o volume. Só depois de esgotar as três é que existe conversa de desconto, e aí é V5.'),

 ('mar','V5','Ele pede desconto','',
  ['Deixa eu levar isso para o Marcelo, do comercial, que é quem avalia condição diferenciada. Já passo para ele com tudo que a gente conversou aqui, você não vai precisar repetir nada.'],
  'Gatilho de risco. **Nunca aplique desconto sozinha**, e nunca anuncie que existe teto.'),

 ('ini','F1','A proposta formal','',
  ['Montei a proposta com tudo fechado. Segue abaixo.',
   'PROPOSTA COMERCIAL · TEAK BRAZIL',
   'CLIENTE: [NOME]   DATA: [DATA]',
   'REFERÊNCIA; UN.; QTD PCT.; NOME DO PRODUTO; PREÇOS',
   '[LINHAS]',
   'SERVIÇO DE CORTE: R$ [VALOR], sendo R$ 3,50 por passada de serra',
   'VALOR TOTAL: R$ [TOTAL]',
   'FRETE: FOB',
   'O preço acima para você retirar aqui em nosso CD em Guarulhos - SP.'],
  '**Texto e anexo nunca no mesmo disparo.** O que anuncia vai num bloco, a proposta no bloco seguinte. **A sigla só aparece aqui**, sempre com a frase explicada ao lado.'),

 ('ini','F2','O pedido para aprovação','',
  ['Ótimo! Então deixo o pedido montado assim para você conferir.',
   '[PEDIDO]',
   'Confere para mim se está tudo certo, e me manda a razão social com CNPJ e o endereço completo com CEP que eu já sigo com o cadastro.'],
  '**Peça as duas coisas juntas aqui.** É o único momento da conversa em que o lead responde pedido longo sem reclamar. O CEP ainda valida o frete, que DDD não define.'),

 ('ini','F3','Ele aprovou','',
  ['Perfeito, obrigada! Já estou lançando aqui.'],
  'E então **pare e registre.** O pedido só existe de fato quando está lançado no Sankhya. Até lá, para o cliente ele é pedido em processamento, nunca pedido confirmado.'),

 ('scr','F4','Ele sumiu depois da proposta','',
  ['Oi [NOME], tudo bem?',
   'Fiquei de te deixar a proposta e ela segue de pé. Se o que travou foi a medida ou o valor, me diz que eu vejo outra alternativa aqui.'],
  '**Uma retomada só, e ela não cobra, ela entrega.** Toda pergunta de condição leva uma saída. Pergunta sem saída faz o cliente sumir de vez.'),

 ('mar','M1','Como entregar ao Marcelo','',
  ['[NOME], vou te passar para o Marcelo, do comercial, que cuida dessa parte pessoalmente.',
   'Já estou mandando para ele tudo que a gente conversou aqui, o produto, a medida, a quantidade e a sua cidade, para você não precisar repetir nada.'],
  'E **registre no CRM** produto, espécie, medida, volume mensal, cidade, segmento e o que falta decidir. O cliente não pode repetir nada.'),

 ('mar','M2','Nunca, em nenhuma mensagem','',
  ['Prometer 100% cerne, sem nó ou sem brancal',
   'Dizer que a madeira vai acinzentando com o sol',
   'Citar ripado sem o lead perguntar',
   'Oferecer corte, catálogo ou foto sem o lead pedir',
   'Prometer cotação de frete',
   'Conceder desconto',
   'Afirmar que o pedido está confirmado sem estar lançado no Sankhya'],
  'E nunca afirmar o que não está na base. **Entregar ao Marcelo é melhor que errar.**'),

 ('sla','X1','O que ainda falta nesta base','',
  ['Condição de pagamento, não está escrita em lugar nenhum',
   'Prazo de produção e de entrega, é do PCP'],
  'As duas coisas que o fechamento pede e que a base ainda não tem. **Enquanto não estiverem escritas, não invente.** Passe ao Marcelo e peça para gravar.'),
]

P2 = pagina('NINA &middot; SCRIPTS DE QUALIFICAÇÃO E DE PREÇO',
            'Fase Q levanta as três informações. Fase V apresenta o valor',
            META, '<div class="gr">' + ''.join(cartao(*c) for c in A) + '</div>',
            LEG2, 'Uma pergunta por mensagem, sempre. Duas na mesma frase rendem meia resposta.')

P3 = pagina('NINA &middot; SCRIPTS DE OBJEÇÃO E DE FECHAMENTO',
            'Fase V trata a objeção de preço. Fase F fecha o pedido',
            META, '<div class="gr">' + ''.join(cartao(*c) for c in B) + '</div>',
            LEG2, 'Condição de pagamento e prazo de entrega ainda não estão na base. Até estarem, passe ao Marcelo.')

io.open('fecha.html','w',encoding='utf-8').write(doc('Fluxo e scripts de fechamento',[P1,P2,P3]))
print('ok')
