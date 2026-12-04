import sys
from PIL import Image
v=sys.argv[1]
for n,k in [(0,'a'),(25,'b'),(50,'c')]: Image.open(f'fr_{v}/{n:03d}.png').convert('RGB').resize((540,960)).save(f'gr_{v}_{k}.jpg',quality=90)
Image.open(f'fr_{v}/012.png').convert('RGB').crop((380,760,700,1080)).resize((448,448)).save(f'gr_{v}_d.jpg',quality=90)
