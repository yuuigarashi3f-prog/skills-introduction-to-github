# 教材 07 の練習用スクリプト: PDF の文章を Markdown に、表を Excel に書き出す
# 使い方: python pdf_to_excel.py 07-survey.pdf
import sys
from pathlib import Path

import pdfplumber                # PDF から文字と表を取り出す
from openpyxl import Workbook    # Excel ファイルを作る
from openpyxl.styles import Font

pdf_path = Path(sys.argv[1])
md_path = pdf_path.with_suffix(".md")     # 07-survey.md
xlsx_path = pdf_path.with_suffix(".xlsx")  # 07-survey.xlsx

wb = Workbook()
ws = wb.active
ws.title = "回答一覧"
text_parts = []
n_rows = 0

with pdfplumber.open(pdf_path) as pdf:
    for page_no, page in enumerate(pdf.pages, start=1):
        tables = page.extract_tables()
        if not tables:
            # 表のないページは、文章として Markdown に残す
            text_parts.append(page.extract_text())
            continue
        for table in tables:
            for row in table:
                if n_rows > 0 and row[0] == "回答番号":
                    continue  # 2 ページ目以降の見出し行は飛ばす
                ws.append(row)
                n_rows += 1

# 見出し行を太字に、数字の列を数値に直す（文字のままだと Excel で平均が出せない）
for cell in ws[1]:
    cell.font = Font(bold=True)
for row in ws.iter_rows(min_row=2):
    for cell in row[:3]:
        if cell.value is not None and str(cell.value).isdigit():
            cell.value = int(cell.value)
ws["G1"] = "満足度の平均"
ws["G2"] = f"=AVERAGE(C2:C{n_rows})"

wb.save(xlsx_path)
md_path.write_text("\n\n".join(text_parts), encoding="utf-8")
print(f"表 {n_rows - 1} 行を {xlsx_path.name} に、文章を {md_path.name} に書き出しました")
