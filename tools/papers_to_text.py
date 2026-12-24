"""Extract text from every PDF under papers/ into papers/txt/."""
import pathlib
from pypdf import PdfReader
root=pathlib.Path(__file__).resolve().parents[1]/'papers'; out=root/'txt'; out.mkdir(exist_ok=True)
n=0
for f in sorted(root.rglob('*.pdf')):
    t='\n'.join(f'--- page {i+1}\n'+(p.extract_text() or '') for i,p in enumerate(PdfReader(f).pages))
    (out/(f.stem+'.txt')).write_text(t,encoding='utf-8'); n+=1
print(n,'papers converted')
