"""palet.py <film-palet.png> <uit.png>: 216 kleuren uit de film plus 40 uit het Homey-logo, anders verkleurt de ring."""
import sys,pathlib
from PIL import Image
a=list(dict.fromkeys(Image.open(sys.argv[1]).convert('RGB').getdata()))[:216]
l=Image.open(pathlib.Path(__file__).parent/'a/works-with-homey.png').convert('RGB').crop((0,0,140,154)).quantize(40).convert('RGB')
b=[k for _,k in l.getcolors(400)]; p=(a+b+[(0,0,0)]*256)[:256]; i=Image.new('RGB',(16,16)); i.putdata(p); i.save(sys.argv[2])
