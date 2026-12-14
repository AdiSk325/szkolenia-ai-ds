"""Eksport materiału „po szkoleniu” (Markdown) do HTML w jasnej wersji stylu cyklu.

Użycie: python po_szkoleniu_pdf.py moduly/NN-x/materialy/po-szkoleniu.md wyjscie.html
Potem PDF: node pdf.js wyjscie.html wyjscie.pdf (A4) albo druk z przeglądarki.
Wymaga: pip install markdown
"""
import re
import sys
import pathlib
import markdown

CSS = """@page { size: A4; margin: 14mm 14mm 12mm; }
body { font-family: 'Inter', 'Segoe UI', Arial, sans-serif; color: #0B1F42; font-size: 10pt; line-height: 1.42; margin: 0; }
.pasek { height: 5mm; background: #2870ED; margin: -14mm -14mm 8mm; }
h1 { font-size: 22pt; line-height: 1.1; margin: 0 0 3mm; }
h2 { font-size: 11pt; color: #2870ED; margin: 6mm 0 2mm; }
h3 { font-size: 10pt; margin: 4mm 0 1mm; }
p, li { margin: 0 0 1.6mm; }
ul, ol { padding-left: 5mm; margin: 0 0 2mm; }
table { width: 100%; border-collapse: collapse; font-size: 8.8pt; margin: 1mm 0 3mm; }
th, td { border-bottom: 0.3mm solid #C9D3E6; padding: 1.3mm 1.5mm; text-align: left; vertical-align: top; }
th { color: #2870ED; }
pre { background: #F1F5FD; border-left: 1.2mm solid #2870ED; padding: 3mm 4mm; white-space: pre-wrap; font-family: 'Inter', Arial, sans-serif; font-size: 9.5pt; }
code { font-family: 'Inter', Arial, sans-serif; }
a { color: #0B1F42; }
blockquote { margin: 0; padding: 2mm 4mm; border-left: 1.2mm solid #FFB547; background: #FFF8EC; }
.stopka { color: #8493AD; font-size: 8pt; margin-top: 6mm; }
"""

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
md = src.read_text(encoding="utf-8")
md = re.sub(r"\]\((?!https?:)[^)]*\)", "]", md)          # linki względne: zostaw tekst
body = markdown.markdown(md, extensions=["tables", "fenced_code"])
body = re.sub(r"\[([^\]]*)\]", r"\1", body)
html = (f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>{src.parent.parent.name}</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap">'
        f'<style>{CSS}</style></head><body><div class="pasek"></div>{body}</body></html>')
out.write_text(html, encoding="utf-8")
print(out)
