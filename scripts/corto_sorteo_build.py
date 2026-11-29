# Vídeo del sorteo «Etiqueta a quien le regalarías este libro» (2 libros, uno de cada). ~8 s.
import sys; sys.path.insert(0,'scripts'); from cortos_lib import *
S=sys.argv[1]; k=K(S); B=S+'/cortos/'
T1,T2=1.3,5.6; DUR=8.0
toni=Image.open('libro_navidad/v01_inicio/P2d_P3_toni.png').convert('RGB').resize((W,H),Image.LANCZOS)
c1=Image.open('libro_pt1/portada_nueva_frontal.png').convert('RGB'); c2=Image.open('libro_navidad/portada.png').convert('RGB')
def sz(c,h): return c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
c1,c2=sz(c1,440),sz(c2,440)
BG=dots(YEL,(245,205,0)); BG2=dots(PINK,(225,25,125))
STEPS=[('1','SÍGUEME'),('2','ETIQUETA A QUIEN LE REGALARÍAS ESTE LIBRO'),('3','¡YA ESTÁS DENTRO!')]
def frame(t):
    if t<T1:
        z=1+0.07*t/T1; im=toni.resize((int(W*z),int(H*z)),Image.LANCZOS); x=(im.width-W)//2; im=im.crop((x,0,x+W,H)); d=ImageDraw.Draw(im)
        ctext(d,190,'SORTEO',k.A(150*pop(t/0.3)),PINK,9)
        if t>0.35: ctext(d,310,'2 LIBROS GRATIS',k.A(80*pop((t-0.35)/0.3)),WHT,7)
        return im
    if t<T2:
        u=t-T1; im=BG.copy(); d=ImageDraw.Draw(im)
        ctext(d,175,'CÓMO PARTICIPAR',k.A(70*pop(u/0.3)),PINK,7)
        y=280
        for i,(n,s) in enumerate(STEPS):
            a=ease((u-0.3-0.7*i)/0.25)
            if a<=0: break
            x=40+int((1-a)*600); f=k.A(50)
            ls=wrap(d,s,f,430); h=max(150,len(ls)*62+40)
            d.rounded_rectangle([x,y,x+580,y+h],radius=22,fill=WHT,outline=BLK,width=5)
            d.ellipse([x+20,y+h/2-48,x+116,y+h/2+48],fill=PINK,outline=BLK,width=4); d.text((x+68,y+h/2),n,font=k.A(62),fill=WHT,anchor='mm',stroke_width=3,stroke_fill=BLK)
            for j,l in enumerate(ls): d.text((x+140,y+h/2+(j-(len(ls)-1)/2)*62),l,font=f,fill=BLK,anchor='lm')
            y+=h+25
        if u>2.4: ctext(d,y+40,'Hasta el 7 de diciembre · Solo España · +18',k.P(27),BLK)
        return im
    u=t-T2; im=BG2.copy(); d=ImageDraw.Draw(im)
    ctext(d,175,'2 GANADORES',k.A(70*pop(u/0.3)),YEL,7)
    for c,cx,ang in ((c1,175,6),(c2,485,-6)):
        e=ease((u-0.1)/0.3); fr=Image.new('RGB',(c.width+12,c.height+12),BLK); fr.paste(c,(6,6))
        r=fr.rotate(ang,expand=True,resample=Image.BICUBIC,fillcolor=(0,0,0)); m=Image.new('L',fr.size,255).rotate(ang,expand=True)
        y=330+int((1-e)*500); im.paste(r,(cx-r.width//2,y),m)
    d=ImageDraw.Draw(im)
    if u>0.4: ctext(d,905,'UN LIBRO DE CADA',k.A(60),WHT,6); ctext(d,975,'Bases en el comentario fijado',k.P(28),WHT,3)
    return im
render(frame,DUR,B+'sorteo_v.mp4',cover_t=0.9,cover_path='libro_navidad/V_sorteo_portada.jpg')
sx=Sfx(DUR); sx.boom(0); sx.pop(0.35); sx.whoosh(T1-0.15); sx.boom(T1,0.5,90)
for i in range(3): sx.pop(T1+0.3+0.7*i,0.45)
sx.whoosh(T2-0.15); sx.ding(T2); sx.ding(T2+0.25,0.25); sx.save(B+'sorteo.wav')
mux(B+'sorteo_v.mp4',B+'sorteo.wav',DUR,'libro_navidad/V_sorteo.mp4')
sheet('libro_navidad/V_sorteo.mp4',[0.1,0.9,1.6,2.6,4.5,5.7,6.5,7.8],B+'hoja_sorteo.png'); print('ok')
