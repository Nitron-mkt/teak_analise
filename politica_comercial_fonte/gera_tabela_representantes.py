import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

SRC = '/tmp/claude-0/-home-user-teak-analise/93138419-2a12-5faf-9c63-b83edfd5b241/scratchpad/tabela/tab.xlsx'
OUT = '/home/user/teak_analise/TABELA_REPRESENTANTES_TEAK_BRAZIL_2026.xlsx'

wb = openpyxl.load_workbook(SRC, data_only=True)
ws = wb['TABELA 182 - DISTRIBUIDORES']

rows = []
for r in range(1, ws.max_row + 1):
    ref = ws.cell(r, 2).value
    un = ws.cell(r, 3).value
    qtd = ws.cell(r, 4).value
    nome = ws.cell(r, 8).value
    pr = ws.cell(r, 9).value
    if not ref or not nome or not isinstance(pr, (int, float)):
        continue
    rows.append((str(ref), str(un or ''), qtd, str(nome), round(pr * 0.95, 2)))

out = openpyxl.Workbook()
sh = out.active
sh.title = 'TABELA REPRESENTANTES 2026'

GREEN = 'FF176B57'
LIGHT = 'FFF4F2EC'
thin = Side(style='thin', color='FFDFE3E1')
border = Border(bottom=thin)

sh['A1'] = 'TEAK BRAZIL'
sh['A1'].font = Font(name='Calibri', size=16, bold=True, color=GREEN)
sh['A2'] = 'TABELA DE REPRESENTANTES 2026'
sh['A2'].font = Font(name='Calibri', size=12, bold=True, color='FF1E2B2E')
sh['A3'] = 'Preços já considerando os 5% de comissionamento do representante. Tabela fechada, sem aplicação de desconto ao cliente.'
sh['A3'].font = Font(name='Calibri', size=9, italic=True, color='FF5A6B6E')

hdr = ['REFERÊNCIA', 'UN.', 'QTD PCT.', 'NOME DO PRODUTO', 'PREÇO']
for c, h in enumerate(hdr, start=1):
    cell = sh.cell(5, c, h)
    cell.font = Font(name='Calibri', size=9, bold=True, color='FFFFFFFF')
    cell.fill = PatternFill('solid', fgColor=GREEN)
    cell.alignment = Alignment(horizontal='left', vertical='center')
sh.row_dimensions[5].height = 22

for i, (ref, un, qtd, nome, pr) in enumerate(rows):
    r = 6 + i
    sh.cell(r, 1, ref)
    sh.cell(r, 2, un)
    sh.cell(r, 3, qtd)
    sh.cell(r, 4, nome)
    c5 = sh.cell(r, 5, pr)
    c5.number_format = 'R$ #,##0.00'
    for c in range(1, 6):
        cell = sh.cell(r, c)
        cell.border = border
        cell.font = Font(name='Calibri', size=10)
        if i % 2 == 1:
            cell.fill = PatternFill('solid', fgColor=LIGHT)
    sh.cell(r, 1).font = Font(name='Calibri', size=10, bold=True)
    c5.font = Font(name='Calibri', size=10, bold=True)

for col, w in zip('ABCDE', [16, 7, 11, 58, 14]):
    sh.column_dimensions[col].width = w
sh.freeze_panes = 'A6'

out.save(OUT)
print('linhas:', len(rows))
print('arquivo:', OUT)
