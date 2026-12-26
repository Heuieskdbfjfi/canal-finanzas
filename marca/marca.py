"""Foto de perfil (800x800) y banner (2048x1152; zona visible en móvil: 1235x338 en el centro)."""
import sys;sys.path.insert(0,"/home/claude/canal/kit")
from dibujo import *
def rayos(c,x,y,w,h,col,n=14):
    c.save();c.rectangle(x,y,w,h);c.clip();c.set_source_rgb(*col);c.paint();c.set_source_rgba(1,1,1,.14)
    for i in range(n):
        a=i*2*math.pi/n;c.move_to(x+w/2,y+h/2);c.arc(x+w/2,y+h/2,2000,a,a+math.pi/n);c.close_path()
    c.fill();c.restore()
s=C.ImageSurface(C.FORMAT_RGB24,800,800);c=C.Context(s);rayos(c,0,0,800,800,BUT)
coin(c,"N",345,745,1.35,1.3,(.5,.1),"flat",(-170,190),(150,200));coin(c,"D",565,830,1.22,1.3,(-.6,-.3),"smug",(-120,130),(120,130));s.write_to_png("marca/foto.png")
s=C.ImageSurface(C.FORMAT_RGB24,2048,1152);c=C.Context(s);rayos(c,0,0,1024,1152,CORAL);rayos(c,1024,0,1024,1152,SKY)
c.rectangle(1016,0,16,1152);c.set_source_rgb(*INK);c.fill()
coin(c,"N",572,744,.62,1.3,(.7,-.1),"happy",(-225,-90),(215,-100));coin(c,"D",1482,744,.8,1.3,(-.7,-.2),"smug",(-160,10),(160,10))
rr(c,690,425,668,300,44);path_fs(c,WHITE,14)
txt(c,"NICKEL",848,560,82);txt(c,"DIME",1236,560,82);c.arc(1062,530,46,0,7);path_fs(c,RED,10);txt(c,"vs",1062,547,48,WHITE)
txt(c,"True money stories.",1024,632,46);txt(c,"A or B? Pick a side.",1024,690,40,RED);s.write_to_png("marca/banner.png")
