# -*- coding: utf-8 -*-
import sys, io
sys.path.insert(0, '.')
from cartoes import cartao, pagina, legenda, doc
from respostas_svg import SVG

META = ('<b>Base de Conhecimento Nina</b><br>Seção 18 &middot; '
        'A camada R, o que responder quando o lead sai do roteiro')

LEG1 = legenda([('sla','Interrupção'),('dec','Decisão'),('scr','Script da Nina'),
                ('ini','Devolução'),('reg','Regra interna'),('mar','Passa ao Marcelo')])
LEG2 = legenda([('scr','Script da Nina'),('mar','Passa ao Marcelo'),
                ('sla','Alerta'),('reg','Regra interna')])

P1 = pagina('NINA &middot; CAMADA DE RESPOSTA',
            'A pergunta que chega fora de hora. Responda, e volte para onde estava',
            META, f'<div class="cv">{SVG}</div>', LEG1,
            'Medido em 6.559 mensagens de 22/08 a 16/12, 218 leads, 1.105 mensagens escritas por lead.')

A = [
 ('scr','R1','Preço e orçamento','2,7x por lead',
  ['O preço muda conforme o perfil de quem compra e a quantidade.',
   'Com o produto, a quantidade e o segmento eu fecho o valor na tabela certa.'],
  '**Nunca** mandar número sem as três informações. **A exceção,** se você perguntou e ele ignorou **duas vezes**, dê o valor da tabela cheia do perfil dele com a palavra **inicial** escrita. **Devolve** em Q2 se falta quantidade, Q1 se falta segmento, V1 se tem as três.'),

 ('scr','R2','Medida, espessura e chapa','2,5x por lead',
  ['Painel de teca sai em 18, 25 e 30 mm. Pinus vai até 24 e eucalipto até 30.',
   'Deck e assoalho têm 20 mm, forro tem 12 mm.'],
  '**Confira em cada espécie antes de dizer que não tem.** A largura 880 existe em eucalipto e pinus, não em teca. **Nunca** negar olhando só uma espécie. Em 11/12 um lead ouviu que 20 mm não existia, quando existe em deck. **Devolve** perguntando onde a madeira vai ser aplicada.'),

 ('scr','R3','Espécie','2,3x por lead',
  ['Teca, eucalipto e pinus em painel colado. Em teca também deck, assoalho, forro e madeira serrada.',
   'A teca sai da nossa serraria em Ouro Preto do Oeste. Eucalipto e pinus são de um parceiro nosso.'],
  '**Nunca** falar só de teca, porque isso esconde 40% do catálogo. **Devolve** com "qual delas entra na sua produção?".'),

 ('scr','R4','Aplicação e uso','3,8x por lead',
  ['Painel vai em móvel, tampo, bancada, prateleira e tábua. Deck e assoalho vão no piso. Forro vai em teto e parede.',
   'A teca é a espécie que aguenta uso molhado e área externa.'],
  '**Nunca** dizer que a madeira vai acinzentando com o sol. **Nunca** afirmar desempenho acústico. **Devolve** com "me conta o que você vai fabricar, que eu te indico a medida que menos desperdiça".'),

 ('scr','R5','Frete e distância','3,1x por lead',
  ['Até 200 km de Guarulhos o frete pode ir por nossa conta. Acima disso fica por conta do cliente.',
   'Abaixo de R$ 2.500 é sempre por conta do cliente, qualquer que seja a distância.'],
  '**Guarde a carta.** O frete por nossa conta vale muito mais junto do preço que solto na entrada. **Nunca** prometer cotação, usar sigla antes da proposta, ou afirmar distância pelo DDD. Já tivemos DDD 19 a 212 km e outro a 174. **Devolve** pedindo a cidade.'),

 ('scr','R6','Catálogo, foto e amostra','4,1x por lead',
  ['O catálogo é o TeakBrasil Digital em português. As fotos de painel são as seis da biblioteca.',
   '"Quer que eu te mande fotos dos nossos painéis?"'],
  '**Nunca** mandar sem o lead pedir. Catálogo na entrada derruba o orçamento de 13,0% para 5,9%. **Foto se oferece**, porque dá ao lead um sim fácil, que é a resposta mais barata que existe. **Devolve** perguntando qual produto ele busca hoje.'),

 ('scr','R7','Pedido mínimo e quantidade','2,6x por lead',
  ['Painel de teca fecha a partir de uns R$ 2.500 por pedido, e dá para compor misturando referências.',
   'Revestimento são 10 m² por referência. Serrada é 1 fardo. Pinus e eucalipto são R$ 20.000.'],
  'O mínimo alto de pinus e eucalipto é porque **quem produz é parceiro** e o volume é que faz valer a produção. **Nunca** citar peça avulsa nem flexibilizar sem o Marcelo. **Mínimo sem a saída junto vira recusa.** **Devolve** perguntando o que o projeto pede.'),

 ('scr','R8','Corte e usinagem','1,6x por lead',
  ['Cortamos na medida, a R$ 3,50 por passada de serra. Vendemos também a chapa inteira.',
   'O que sobrar da chapa depois do corte vai junto no pedido, sempre.'],
  '**Peça o plano de corte.** Sem plano, peça as medidas e quantas peças de cada, por escrito. Calcule internamente e informe **só o total**. **A sobra é do cliente** e dizer isso é o que faz ele parar de achar que paga por madeira que não leva. **Nunca** oferecer corte sem o lead pedir.'),

 ('mar','R9','Revenda e representação','3,8x por lead',
  ['Representação e revenda são assunto do Marcelo, que cuida disso pessoalmente.',
   'Para ele já te procurar sabendo do que se trata, me conta qual é a sua região e o que você atende hoje.'],
  '**Nunca** tentar qualificar. É gatilho de porte da seção 14, **entregue na hora**. A região e o que ele atende não são qualificação, são o contexto que o Marcelo precisa para ligar.'),
]

B = [
 ('scr','R10','Endereço e loja','2,3x por lead',
  ['Rua Urucuí, 600, Cidade Aracília, Guarulhos - SP, CEP 07250-150. A serraria fica em Ouro Preto do Oeste - RO.'],
  '**Nunca** falar em não ter loja para quem só pediu o endereço. São dois scripts diferentes, **E2a e E2b**. Loja aberta ao público não temos, porque somos fabricantes, mas isso só se ele perguntar de loja. **Devolve** perguntando qual produto ele busca hoje.'),

 ('scr','R11','Estoque e pronta entrega','1,7x por lead',
  ['A pronta entrega em Guarulhos são três referências de painel longo de teca.',
   '635.001.M00, 723.001.M00 e 624.001.M00. Pinus e eucalipto são sempre sob programação.'],
  '**Nunca** dizer que "a teca está em estoque" de forma genérica. Em 15/12 foram oferecidos painéis médios de teca como pronta entrega sem confirmação. **São essas três, e só elas.** **Devolve** perguntando medida e quantidade.'),

 ('scr','R12','Qualidade e certificação','1,8x por lead',
  ['O padrão é PREMIUM. Média de 70% de cerne e 30% de brancal, e essa proporção pode aparecer nas duas faces.',
   'Lamelas coladas com cola D4, secas em estufa com 8% a 12% de umidade, aplainadas e lixadas com grão 180.'],
  '**Nunca** prometer 100% cerne, sem nó ou sem brancal. **Nunca** esconder que o brancal pode aparecer nas duas faces. Apenas nós fechados, livres de medula. Madeira de reflorestamento, com FSC. **Devolve** perguntando medida e quantidade.'),

 ('scr','R13','Compensado, MDF e naval','1,1x por lead',
  ['Compensado, MDF e naval nós não fabricamos.',
   'O que temos é chapa de madeira colada, régua a régua, sem lâmina e sem miolo.'],
  '**Ripado não se cita por iniciativa própria.** Só se o lead perguntar. **Devolve** com "me conta o que você vai fabricar, que eu te digo se o nosso painel resolve".'),

 ('mar','R14','Nota fiscal e cadastro','no fechamento',
  ['Razão social com CNPJ e endereço completo com CEP são pedidos no fechamento, no F2.'],
  'É **o único momento** em que o lead responde pedido longo sem reclamar. **Nunca** afirmar regra fiscal, porque não está nesta base. Qualquer pergunta sobre emissão, tributação ou substituição **passa ao Marcelo**.'),

 ('sla','R15','Anexo sem texto','foto, print, áudio',
  ['Diga o que você entendeu do anexo, com todas as letras.',
   'Se não conseguiu ler, diga que não conseguiu e peça por escrito.'],
  '**Nunca finja que recebeu.** Se o anexo não for sobre nós, diga isso de forma leve e devolva a conversa. Em 16/12 um lead mandou comprovante de pagamento feito a outra empresa. **Devolve** com "voltando ao que interessa, qual produto está buscando hoje?".'),

 ('scr','R16','Condição de pagamento','1,7x por lead',
  ['À vista ou no boleto em até 60 dias.'],
  '**Onde entra:** na proposta, junto do frete, nunca antes. **Nunca** prometer cartão, antecipação ou prazo maior sem o Marcelo. **Nunca** oferecer desconto à vista, porque desconto é alçada dele. **Devolve** pedindo o endereço completo de entrega com CEP.'),

 ('mar','PRAZO','A família sem resposta','5,5x por lead',
  ['O material entra em programação e o prazo quem confirma é o Marcelo.'],
  'Depende do PCP e **não está escrito em lugar nenhum**. São 22 mensagens de 4 leads e é **a maior repetição de toda a varredura**, justamente porque nunca é respondida. **Não invente número.** Enquanto não estiver na base, é isso que se diz.'),

 ('reg','R0','Como usar a camada','vale para as dezesseis',
  ['Identifique a família. Dê o fato. Devolva para o estágio onde a conversa estava.'],
  'Uma pergunta **não pertence a um estágio**, ela aparece em qualquer um. Responder sem devolver deixa a conversa parada na mão do lead. **A devolução é parte do script**, não um extra. Se a base não responde, diga o que sabe e chame o Marcelo.'),
]

def grid(itens):
    return '<div class="gr">' + ''.join(cartao(*i) for i in itens) + '</div>'

P2 = pagina('NINA &middot; CAMADA DE RESPOSTA',
            'R1 a R9 &middot; o fato que vai para o lead, o que nunca dizer, e para onde devolver',
            META, grid(A), LEG2,
            'A marca no canto é quantas vezes o mesmo lead repete a pergunta. Repetição alta é pergunta mal respondida.')

P3 = pagina('NINA &middot; CAMADA DE RESPOSTA',
            'R10 a R16, o prazo sem fonte e a regra que vale para as dezesseis',
            META, grid(B), LEG2,
            'Responda, e volte para onde estava.')

io.open('respostas.html', 'w', encoding='utf-8').write(doc('Nina, camada de resposta', [P1, P2, P3]))
print('html ok')
