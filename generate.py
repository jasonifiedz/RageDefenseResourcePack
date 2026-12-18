"""Original pixel art for the optional client pack. No Mojang textures are included."""
from PIL import Image,ImageDraw
import json,io,pathlib
root=pathlib.Path(__file__).resolve().parent
def write(name,data):
 path=root/name
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_bytes(data)
def store(name,obj): write(name,(json.dumps(obj,indent=2)+'\n').encode())
def save(path):
 f=io.BytesIO(); (im.resize((64,64),Image.Resampling.NEAREST) if path.startswith('item/') else im).save(f,format='PNG');write('assets/minecraft/textures/'+path+'.png',f.getvalue())
def start(w,h):
 global im,d
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
ink='#100f1e';night='#111b27';blue='#344758';steel='#8297a0';white='#fcf9da';brass='#ffb347';shadow='#8d432b';gold='#ffdf82';teal='#52ecda';green='#157b8c';wood='#ae5833';light='#db8357'
def box(x,y,w,h,c,edge=None):
 d.rectangle((x,y,x+w-1,y+h-1),c,edge)
def line(points,c,t=1):d.line(points,c,t,joint='curve')
def poly(points,c,edge=None):d.polygon(points,c,edge)
def bevel(x,y,w,h,hi,lo,mid):
 box(x,y,w,h,ink);box(x+1,y+1,w-2,h-2,lo);box(x+1,y+1,w-2,h-3,hi);box(x+2,y+2,w-4,h-4,mid)
def gem(x,y,r):
 poly([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],green,ink)
 poly([(x,y-r+1),(x,y+r-2),(x-r+1,y)],teal)
 line([(x-1,y-1),(x,y-2)],white)
def bolt(x,y):
 box(x-1,y-1,3,3,shadow);box(x-1,y-1,2,2,brass);box(x-1,y-1,1,1,white)
start(182,22)
bevel(0,0,182,22,brass,shadow,night)
for i in range(9):
 x=2+20*i
 box(x,2,18,18,'#232837');box(x,2,18,1,blue);box(x,19,18,1,ink)
 if i:box(x-2,3,1,16,blue)
 box(x+7,20,4,1,shadow)
save('gui/sprites/hud/hotbar')
start(24,23)
box(0,0,24,23,None,ink);box(1,1,22,21,None,gold);box(2,2,20,19,None,brass);line([(9,1),(12,4),(15,1)],white,2)
for x in [2,22]:
 for y in [2,21]:bolt(x,y)
save('gui/sprites/hud/hotbar_selection')
start(256,256)
bevel(0,0,176,166,gold,shadow,night)
bevel(3,3,170,160,blue,ink,'#252d41')
for x in [3,173]:
 for y in [3,163]:bolt(x,y)
def slot(x,y,c=night):
 box(x-1,y-1,18,18,steel);box(x-1,y-1,18,17,ink);box(x,y,16,16,c)
for y in range(8,70,18):slot(8,y)
bevel(25,7,54,72,shadow,blue,night)
for y in range(10,76):
 t=(y-10)/66
 box(28,y,48,1,(int(42-21*t),int(83-53*t),int(94-48*t),255))
for x in range(28,76):
 h=1+int(abs(x-52)*.9)+((x//4)%3)*3
 box(x,75-h,1,h,'#1c3542')
for x,y in [(33,18),(70,26),(59,16),(41,35),(63,42),(35,47)]:box(x,y,1,1,teal)
box(95,6,69,13,'#edc991')
for y in [20,38]:
 for x in [98,116]:slot(x,y)
slot(154,30);slot(77,62)
poly([(137,35),(144,35),(144,32),(151,38),(144,44),(144,41),(137,41)],brass)
for j in range(3):
 for i in range(9):slot(8+i*18,84+j*18,'#26364a' if j==1 else night)
for i in range(9):
 slot(8+i*18,142,night);box(14+i*18,159,4,1,brass)
for x in (102,156):
 for i in range(3):
  u=x+i*4 if x<130 else x-i*4
  poly([(u,65),(u-2,60+i),(u+2,63),(u+3,66)],green)
line([(98,65),(163,65)],brass);gem(130,65,6)
save('gui/container/inventory')
# Standard container layout. Minecraft stitches the lower section beneath the active rows.
start(256,256)
bevel(0,0,176,222,gold,shadow,night)
box(5,4,166,12,'#efd5a1')
box(5,127,166,11,'#efd5a1')
for y in [18,36,54,72,90,108,140,158,176,198]:
 for i in range(9):slot(8+i*18,y,'#253447' if y==36 else night)
for x in [3,173]:
 for y in [3,218]:bolt(x,y)
save('gui/container/generic_54')
# Hand-drawn 32px silhouettes. Raised edges catch light from the upper left.
from PIL import ImageFilter
bronze='#b26130'; umber='#582e2e'; sun='#ffe897'
sea='#09727a'; mint='#8bffec'; ice='#e4fffc'; fog='#bcd2d4'
slate='#42516b'; amethyst='#9560df'; lilac='#e7baff'
def outline():
 global im,d
 mask=im.getchannel("A").filter(ImageFilter.MaxFilter(3))
 under=Image.new('RGBA',im.size,ink);under.putalpha(mask)
 im=Image.alpha_composite(under,im);d=ImageDraw.Draw(im)
def model(name):
 return {"type":"minecraft:model","model":"minecraft:item/rd_"+name}
def finish(name,bow=False):
 outline();save('item/rd_'+name)
 data={'parent':'minecraft:item/generated','textures':{'layer0':model(name)['model']}}
 if bow:
  data['parent']='minecraft:item/bow'
  data['display']={f'firstperson_{side}hand':{'rotation':[0,-90,25],'translation':[1,3.6,1],'scale':[.49]*3} for side in ('right','left')}
 elif name in ('golden_pickaxe','diamond_sword','shears','crossbow'):
  data['parent']='minecraft:item/handheld'
  data['display']={f'firstperson_{side}hand':{'rotation':[0,-90,25],'translation':[1.2,3,1],'scale':[.55]*3} for side in ('right','left')}
 else:
  data['display']={f'firstperson_{side}hand':{'rotation':[0,-35,8],'translation':[0,1.5,0],'scale':[.32]*3} for side in ('right','left')}
 store('assets/minecraft/models/item/rd_'+name+'.json',data)
 if not bow:store('assets/minecraft/items/'+name+'.json',{'model':model(name)})
 start(32,32)
def rod(a,b):
 for w,c in [(6,ink),(4,umber),(2,light)]:line([a,b],c,w)
def jewel(x,y,r=4):
 gem(x,y,r);box(x-1,y-1,2,2,ice)
def goldbar(points,w=5):
 line(points,ink,w+2);line(points,bronze,w);line(points,brass,w-2)
 line([(x-1,y-1) for x,y in points],sun)
def flare(x,y):
 line([(x-2,y),(x+2,y)],mint);line([(x,y-2),(x,y+2)],mint);box(x,y,1,1,white)
start(32,32)
# Four distinct profiles, with the nock moving back as draw increases.
for k,name in enumerate(['bow','bow_draw','bow_half','bow_full']):
 n=[16,20,24,28][k];a=2+k*2
 line([(a,29),(n,n),(29,a)],fog if k<3 else mint)
 for flip in [False,True]:
  def arm(pts):return [(y,x) if flip else (x,y) for x,y in pts]
  path=arm([(10,11),(5+k,15),(4+k,20),(a+2,24),(a,29)])
  line(path,umber,4);line(path,brass,2)
  line(arm([(8,12),(4+k,16),(4+k,19)]),sun,2)
  poly(arm([(10,11),(2+k,12),(6+k,16),(5+k,21),(10,16)]),sea,ink)
  line(arm([(3+k,13),(6+k,14),(7+k,17)]),mint)
  bolt(*arm([(a+2,24)])[0])
  line(arm([(a,28),(a-1,30)]),ice,2)
 goldbar([(7,14),(14,7)],6)
 if k:
  tip=[0,1,3,6][k]
  line([(tip+2,tip+2),(n,n)],ink,3)
  line([(tip+2,tip+2),(n,n)],white)
  poly([(tip,tip),(tip+8,tip+3),(tip+4,tip+4),(tip+3,tip+8)],teal,ink)
  line([(tip+1,tip+1),(tip+5,tip+3)],ice)
  line([(n-3,n-6),(n,n-3),(n,n)],teal,2)
  line([(n-6,n-3),(n-3,n),(n,n)],teal,2)
 jewel(10,10,4)
 if k==3:flare(17,6);flare(6,17);flare(26,26)
 finish(name,True)
store('assets/minecraft/items/bow.json',{'model':{'type':'minecraft:condition','property':'minecraft:using_item',
 'on_false':model('bow'),'on_true':{'type':'minecraft:range_dispatch','property':'minecraft:use_duration',
 'fallback':model('bow_draw'),'entries':[{'threshold':12,'model':model('bow_half')},{'threshold':20,'model':model('bow_full')}]}}})
# Crystal blade with a split fuller and swept guard.
rod((4,27),(12,19))
poly([(8,19),(23,3),(30,1),(28,9),(13,23)],sea)
poly([(8,19),(23,3),(30,1),(11,21)],mint)
line([(10,18),(24,4),(28,3)],ice,2)
line([(14,18),(25,7)],teal,2)
line([(15,20),(27,8)],mint)
goldbar([(4,13),(5,18),(13,22),(17,26),(21,26)],4)
jewel(10,21);bolt(4,27);flare(22,6);finish('diamond_sword')
rod((4,27),(19,11))
for i in [4,8,12]:line([(i-1,29-i),(i+2,32-i)],sun,2)
poly([(3,7),(10,3),(17,3),(25,8),(29,16),(28,23),(24,27),(24,19),(19,13),(14,9),(9,7)],bronze)
line([(4,6),(11,3),(17,4),(25,9),(28,16)],sun,2)
line([(8,6),(15,6),(22,10),(26,16),(25,21)],brass,3)
jewel(18,10);flare(9,4);finish('golden_pickaxe')
# Copper auger and staggered belt segments.
for i in range(4):
 w=18-4*i;y=15+i*4
 poly([(16-w//2,y),(16+w//2,y-3),(16+w//2,y+1),(16-w//2,y+4)],slate,ink)
 line([(17-w//2,y+1),(15+w//2,y-2)],fog,2)
bevel(4,5,24,11,sun,umber,light);bevel(8,2,16,5,fog,slate,steel)
for x in [6,23]:box(x,7,3,7,bronze);bolt(x+1,9)
jewel(16,11);finish('copper_bulb')
for i in range(3):
 x=3+6*i;y=15-6*i
 bevel(x,y,14,14,steel,ink,slate)
 line([(x+4,y+4),(x+9,y+4),(x+9,y+9)],mint,2)
for a,b in [((2,16),(16,2)),((15,29),(29,15))]:goldbar([a,b],3)
finish('powered_rail')
rod((4,27),(25,6))
line([(3,12),(6,25),(20,28)],fog)
goldbar([(3,12),(8,7),(14,12),(22,17),(25,24),(20,28)])
line([(7,24),(26,5)],mint,2)
poly([(20,5),(29,2),(26,11)],ice,sea);jewel(15,16);finish('crossbow')
for y,c,t in [(24,bronze,sun),(16,sea,mint),(8,sea,ice)]:
 poly([(4,y),(15,y-7),(27,y),(25,y+5),(15,y-1),(6,y+5)],c,ink)
 line([(5,y),(15,y-6),(26,y)],t,2)
flare(24,5);finish('smithing_table')
rod((5,26),(21,10))
poly([(12,6),(20,2),(17,8),(23,14),(29,10),(27,18),(21,19),(13,12)],bronze,ink)
line([(13,6),(19,3),(16,8),(22,15),(28,12)],sun,2)
line([(14,10),(21,17),(26,17)],brass,2)
jewel(6,25,3);finish('shears')
for r,c in [(14,umber),(13,sun),(12,bronze),(10,ink),(9,green),(8,night)]:
 d.ellipse((16-r,16-r,16+r,16+r),c)
for x,y in [(4,16),(16,4),(28,16),(16,28)]:bolt(x,y)
poly([(13,10),(22,16),(13,22)],teal);line([(13,11),(19,15)],ice);finish('clock')
rod((5,27),(17,15));goldbar([(4,21),(10,27)],3)
for r,c in [(10,umber),(9,sun),(8,brass),(7,ink),(6,green)]:
 d.ellipse((20-r,12-r,20+r,12+r),c)
d.arc((15,7,25,17),190,300,fill=mint,width=2)
box(17,10,3,2,ice);finish('spyglass')
bevel(5,3,22,25,brass,umber,'#493467')
bevel(7,4,18,18,lilac,'#302445','#613879')
line([(8,23),(24,23)],sun,3);line([(8,22),(24,22)],ice)
box(8,5,2,15,brass);box(19,22,4,8,'#d65365')
jewel(17,13,6);flare(22,8);finish('enchanted_book')
# Menu-only models. Plain survival items keep their normal appearance.
def badge(name):
 outline();save('item/rd_'+name)
 store('assets/minecraft/models/item/rd_'+name+'.json',{'parent':'minecraft:item/generated','textures':{'layer0':model(name)['model']}})
 store('assets/minecraft/items/'+name+'.json',{'model':{'type':'minecraft:select','property':'minecraft:custom_model_data',
     'cases':[{'when':'chalkvale','model':model(name)}],
     'fallback':{'type':'minecraft:model','model':{'piston':'minecraft:block/piston_inventory','lightning_rod':'minecraft:block/lightning_rod'}.get(name,'minecraft:item/'+name)}}})
 start(32,32)
for name,c in [('spectral_arrow',sun),('arrow',mint)]:
 for x,y in [(6,23),(9,20)]:
  line([(x,y-3),(x,y+2),(x+4,y+2)],teal,3)
 rod((5,26),(23,8))
 poly([(13,8),(29,2),(24,17),(20,12)],c,bronze)
 line([(17,8),(27,4),(21,11)],ice,2)
 if name=='spectral_arrow':flare(13,6);flare(25,19)
 badge(name)
for ang in range(0,360,45):
 d.arc((3,3,29,29),ang-10,ang+10,brass,6)
for r,c in [(11,bronze),(10,sun),(8,shadow),(6,night)]:d.ellipse((16-r,16-r,16+r,16+r),c)
jewel(16,16);badge('piston')
for x,y in [(15,11),(10,20),(21,22)]:
 poly([(x-7,y-2),(x,y-6),(x+7,y-2),(x+6,y+3),(x,y+6),(x-7,y+2)],bronze,ink)
 poly([(x-6,y-2),(x,y-5),(x+6,y-2),(x,y+1)],light)
 line([(x-5,y-2),(x,y-5),(x+4,y-3)],sun)
 line([(x,y+2),(x+5,y)],sea,2)
badge('raw_copper')
poly([(15,3),(26,3),(18,13),(26,12),(9,29),(13,18),(6,18)],green)
poly([(16,4),(23,4),(15,15),(22,14),(12,25),(15,16),(9,16)],mint)
flare(10,9);flare(23,22);badge('lightning_rod')
jewel(16,15,12);line([(6,20),(16,28),(26,20)],brass,3);flare(21,7);badge('heart_of_the_sea')
d.ellipse((6,10,26,29),slate,ice,2);d.ellipse((9,14,23,26),amethyst)
bevel(11,4,10,8,brass,bronze,wood);flare(14,18);flare(23,14);badge('experience_bottle')
line([(10,15),(15,20),(23,10)],mint,4);badge('lime_stained_glass_pane')
line([(9,16),(23,16)],sun,3);line([(16,9),(16,23)],sun,3);badge('yellow_stained_glass_pane')
d.arc((12,8,20,18),180,360,fog,2);box(10,14,13,10,steel,ink);box(15,17,3,4,night);badge('black_stained_glass_pane')

import hero_models
hero_models.generate()
