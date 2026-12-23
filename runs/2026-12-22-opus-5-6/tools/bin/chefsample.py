import numpy as np
from PIL import Image, ImageFilter
S='/private/tmp/claude-501/s/787324840394/scratchpad/'
def L(f): return np.asarray(Image.open(f).convert('RGB').resize((1914,1076)).filter(ImageFilter.GaussianBlur(1.2)),float)
a=L(S+'f30h/1024.jpg'); b=L(S+'frames/strip/n1024.jpg'); X=list(range(1532,1600,6))
for y in range(108,162,4): print(y,' '.join(f'{a[y,x,1]:4.0f}' for x in X),'  | ',' '.join(f'{b[y,x,1]:4.0f}' for x in X))
