"""Rebuild the four-page proof using the verified records and witness coordinates."""
from io import BytesIO
from pathlib import Path
import subprocess
import sys
import os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

root = Path(__file__).resolve().parents[1]
os.chdir(root)
sys.path.insert(0,str(root))
from audit_inputs import half, check_color
from replay import check_records,check_unsplit
tmp = root / 'build/paper'
out = root / 'output/pdf'
tmp.mkdir(exist_ok=True, parents=True)
out.mkdir(exist_ok=True, parents=True)
for p in (0,1): check_color(p)
rows={(p,int(l.split()[0])):l for p in (0,1) for l in Path(f'input{p}.txt').read_text().splitlines()}
records=check_records(rows,Path('results.txt').read_text().splitlines())
check_unsplit(rows,records)
totals={key:sum(int(line.split()[5]) for job,line in records.items() if job[:2]==key) for key in rows}
assert all(totals.values())
def number(n): return f'{n:,}'
tables=[]
for p in (0,1):
    part=[r'\begin{minipage}[t]{.484\linewidth}\centering',r'\barhead{COLOR '+str(p)+r'}\par\smallskip',
          r'\begin{tabular}{rrr}\toprule ID&$R$&Visits\\ \midrule']
    for i in sorted(i for q,i in rows if q==p):
        part.append(f'{i} & {rows[p,i].split()[2]} & {number(totals[p,i])}'+r'\\')
    part.append(r'\midrule\multicolumn{2}{l}{Total}&'+number(sum(n for (q,i),n in totals.items() if p==q))+r'\\ \bottomrule\end{tabular}\end{minipage}')
    tables.append('\n'.join(part))
(tmp/'totals.tex').write_text(r'\newcommand{\visits}{'+number(sum(totals.values()))+'}\n')
(tmp/'table.tex').write_text('\n\\hfill\n'.join(tables))
# Draw the exact constructions, with y increasing upwards.
c=Canvas(str(tmp/'boards.pdf'),pagesize=(490,247))
for p in (0,1):
    left=8+251*p
    size=8.85
    c.setFillColor(HexColor('#076C58'))
    c.setFont('Helvetica-Bold',9)
    c.drawString(left,234,'COLOR '+str(p)+'    /    '+str(313-p)+' ELIGIBLE CELLS')
    for x in range(-12,13):
        for y in range(-12,13):
            c.setFillColor(HexColor('#D6E6DD' if (x+y)%2==p else '#F6F5EE'))
            c.rect(left+(x+12)*size,4+(y+12)*size,size+.06,size+.06,stroke=0,fill=1)
    c.setFillColor(HexColor('#C1400D'))
    for x,y in half[p]:
        for e in (-1,1):
            c.circle(left+(e*x+12.5)*size,4+(e*y+12.5)*size,3.55,stroke=0,fill=1)
c.save()
with (tmp/'points.tex').open('w') as f:
    for p,coords in enumerate(half):
        f.write(r'{\small\textbf{\textcolor{sea}{Color '+str(p)+r'.}}\enspace ')
        f.write(', '.join(r'\('+str((x,y)).replace(' ','')+r'\)' for x,y in coords))
        f.write('.\\par}\n')
(tmp/'record.tex').write_bytes((root/'paper/record.tex').read_bytes())
subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',str(root/'paper/m25.tex')],cwd=tmp,check=True)
reader = PdfReader(tmp / 'm25.pdf')
assert len(reader.pages)==4
writer = PdfWriter()
writer.add_metadata({'/Title':'The monochromatic no-three-in-line number of the 25 by 25 grid'})
for n, (page, head) in enumerate(zip(reader.pages, ['CONSTRUCTIONS', 'COUNTING', 'EXHAUSTION','REPRODUCTION']), 1):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    m = 22 * 72 / 25.4
    buf = BytesIO()
    c = Canvas(buf, pagesize=(w, h))
    c.setFillColor(HexColor('#076C58'))
    c.setFont('Helvetica-Bold', 8.6)
    c.drawString(m, h-39, 'DISCRETE GEOMETRY     /     M25')
    c.drawRightString(w-m, h-39, head)
    c.setStrokeColor(HexColor('#B5CCC9'))
    c.setLineWidth(.65)
    c.line(m, h-48, w-m, h-48)
    c.line(m, 44, w-m, 44)
    c.setFillColor(HexColor('#435968'))
    c.setFont('Helvetica', 9)
    c.drawString(m, 29, 'The checkerboard no-three-in-line problem     /     29 December 2026')
    c.drawRightString(w-m, 29, f'{n}   /   4')
    c.save()
    page.merge_page(PdfReader(buf).pages[0])
    writer.add_page(page)
writer.write(out / 'M25.pdf')
