import sys, numpy as np
names = {
1:['A4,A10','A5','A7','A8','B5','B6','C2','G7','G9','G16'],
2:['G25','G27','P1','P2,P11','P5','P7,P13','P16','P17','P18',None],
3:['G1','G10','G13','G17','G26','P3','P6','P7','P15','P20'],
4:['A5,A7','B2','D2,D3','G3','G15',None,'B1','D2','P2','P9'],
5:['A1','A2','B3','P4','P26','P28',None,'G7,G8','G12',None],
6:['G2','G11','G30','P10','P27','P29','pIP10',None,None,None]}
d = sys.argv[1]
dims=[tuple(map(int,l.split())) for l in open(d+'/dims.txt')]
for i in range(1,7):
    w,h = dims[i-1]
    a = np.fromfile(f'{d}/row{i}.rgb',dtype=np.uint8).reshape(h,w,3).astype(int)
    a = a[:190]   # map area only, above labels
    R,G,B = a[...,0],a[...,1],a[...,2]
    red = (R>170)&(G<100)&(B<100)
    col = ((np.max(a,axis=2)-np.min(a,axis=2))>60)  # any saturated colour (density map)
    for c,n in enumerate(names[i]):
        if n is None: continue
        x0,x1 = c*200, (c+1)*200
        print(f'row{i} {n:8s} red={red[:,x0:x1].sum():6d} coloured={col[:,x0:x1].sum():6d}')
