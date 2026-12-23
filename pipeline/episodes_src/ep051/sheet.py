import sys,glob
from PIL import Image
f=sorted(glob.glob('still_*.jpg')); n=len(f); c=8; w=200; h=356; r=-(-n//c); S=Image.new('RGB',(c*w,r*h))
for i,x in enumerate(f): S.paste(Image.open(x).resize((w,h)),((i%c)*w,(i//c)*h))
S.save('sheet.jpg',quality=88)
