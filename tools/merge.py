"""Join the newest PDF of each chapter into one book with bookmarks."""
import pathlib
from pypdf import PdfWriter
root=pathlib.Path(__file__).resolve().parents[1]; w=PdfWriter()
for n in range(1,10):
    p=sorted((root/f'chapters/ch{n}').glob('*.pdf'),key=lambda f:f.stat().st_mtime)
    if p: w.append(str(p[-1]),outline_item=p[-1].stem); print('added',p[-1].name)
    else: print('MISSING chapter',n)
w.write(str(root/'AQA Physics textbook.pdf'))
