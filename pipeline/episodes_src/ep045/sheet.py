import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1])); s=Image.new('RGB',(8*200,-(-len(f)//8)*354))
for i,p in enumerate(f): s.paste(Image.open(p).resize((198,352)),(i%8*200,i//8*354))
s.save(sys.argv[2],quality=88)
