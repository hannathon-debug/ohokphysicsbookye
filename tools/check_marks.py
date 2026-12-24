"""Run after a chapter build. Compares marks in each question of book.html with (1)s in its answer."""
import pathlib,re
s=(pathlib.Path(__file__).resolve().parents[1]/'book.html').read_text(encoding='utf-8')
Q=[sum(map(int,re.findall(r'\((\d+) marks?\)',q.split('<div class="blk')[0]))) for q in re.split(r'<div class="ques">',s)[1:]]
A=[(re.sub('<[^>]+>','',a)[:60],a.count('(1)</b>')) for a in re.split(r'<div class="ans">',s)[1:]]
A=[a for a in A if not a[0].startswith('Chall')]
A=A[len(A)-len(Q):]  # drops the prior knowledge answers at the start
print(len(Q),'questions,',sum(Q),'marks')
for i,(q,a) in enumerate(zip(Q,A),1):
    if q!=a[1]: print(f'CHECK question {i}: {q} marks, answer shows {a[1]}: {a[0]}')
print('Levels-marked questions and "2 marks for all four" answers are expected here. Explain every other line.')
