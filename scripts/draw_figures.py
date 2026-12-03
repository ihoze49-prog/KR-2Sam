"""Draw English SVG figures from precomputed CSVs; standard library only."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'results'
def read(n):
 with (OUT/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def chart(name,title,series,labels,xmin,xmax,ymax,xticks,xtitle):
 W,H=1000,500;L,R,T,B=82,30,95,75;X=lambda x:L+(W-L-R)*(x-xmin)/(xmax-xmin);Y=lambda y:H-B-(H-B-T)*y/ymax
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="100%" height="100%" fill="white"/>','<g font-family="Arial, sans-serif" fill="#243447">',f'<text x="{L}" y="34" font-size="24" font-weight="bold">{title}</text>']
 for i,(label,color) in enumerate(labels):
  x=L+240*i;svg.extend([f'<line x1="{x}" y1="62" x2="{x+28}" y2="62" stroke="{color}" stroke-width="3"/>',f'<text x="{x+36}" y="67" font-size="14">{label}</text>'])
 for i in range(6):
  y=ymax*i/5;svg.extend([f'<line x1="{L}" y1="{Y(y)}" x2="{W-R}" y2="{Y(y)}" stroke="#dce3ea"/>',f'<text x="{L-10}" y="{Y(y)+5}" text-anchor="end" font-size="13">{y:.0f}%</text>'])
 for x,lab in xticks:svg.append(f'<text x="{X(x)}" y="{H-B+22}" text-anchor="middle" font-size="13">{lab}</text>')
 for vals,(_,color) in zip(series,labels):svg.append('<polyline fill="none" stroke="'+color+'" stroke-width="2.3" points="'+' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y in vals)+'"/>')
 svg.extend([f'<text x="{(L+W-R)/2}" y="{H-14}" text-anchor="middle" font-size="15">{xtitle}</text>','</g></svg>']);(OUT/name).write_text('\n'.join(svg),encoding='utf-8')
rows=read('chapter_statistics.csv');colors=[('Explicit 4/4','#245d83'),('Explicit ≥3/4','#a85d26'),('Screened 4/4','#42856a')];metrics=['strict4_per_position','relax4_per_position','screen4_per_position']
chart('chapter_density.svg','Explicit variant evidence by CATSS chapter',[[(int(r['section']),100*float(r[k])) for r in rows] for k in metrics],colors,1,24,40,[(i,str(i)) for i in range(1,25)],'CATSS chapter')
rows=[r for r in read('moving_windows.csv') if r['width']=='200'];metrics=['strict4_per_position','full5_coverage'];colors=[('Explicit 4/4','#245d83'),('Full-five coverage','#a85d26')];ys=[[(int(r['start_position'])+99.5,100*float(r[k])) for r in rows] for k in metrics]; ymax=max(40,10*int(max(y for s in ys for _,y in s)/10+1))
chart('moving_window_200.svg','Moving evidence densities (200 positions, step 50)',ys,colors,1,17904,ymax,[(i,f'{i:,}') for i in [1,3000,6000,9000,12000,15000,17904]],'CATSS lemma position (window midpoint)')
