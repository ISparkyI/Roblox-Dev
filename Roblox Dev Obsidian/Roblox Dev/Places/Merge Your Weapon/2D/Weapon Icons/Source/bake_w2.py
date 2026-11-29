import numpy as np, glob, json
from PIL import Image
D='/tmp/claude-tool-results/2dc1b62d-cf10-5a62-9f54-14b777c3deef/'
pairs=[(36,'1795260540847','1795260547696'),(48,'1795260560017','1795260567994'),(60,'1795260588712','1795260596897')]
def f(t): return glob.glob(D+f'*{t}*.jpg')[0]
CW,CH=380,270
icons={}
for first,k,w in pairs:
    K=np.asarray(Image.open(f(k)).convert('RGB')).astype(np.float32)/255
    Wt=np.asarray(Image.open(f(w)).convert('RGB')).astype(np.float32)/255
    for i in range(12):
        tier=first+i
        if tier>70: break
        x0=20+(i%4)*(CW+10)+2; y0=40+(i//4)*(CH+10)+2; x1=x0+CW-4; y1=y0+CH-4
        k_=K[y0:y1,x0:x1]; w_=Wt[y0:y1,x0:x1]
        a=1-(w_-k_).mean(axis=2); a=np.clip((a-0.05)/0.9,0,1)
        col=np.where(a[...,None]>0.02,np.clip(k_/np.maximum(a[...,None],1e-3),0,1),0)
        ys,xs=np.where(a>0.1); pad=3
        cy0,cy1,cx0,cx1=max(ys.min()-pad,0),ys.max()+pad,max(xs.min()-pad,0),xs.max()+pad
        rgba=np.dstack([col,a])[cy0:cy1,cx0:cx1]
        pm=rgba.copy(); pm[...,:3]*=pm[...,3:4]
        icons[tier]=Image.fromarray((pm*255+0.5).astype(np.uint8),'RGBA')
CELL=256; M=10
old3=np.asarray(Image.open('/mnt/user-data/uploads/Roblox Dev Obsidian/Roblox Dev/Places/Merge Your Weapon/2D/Weapon Icons/WeaponIcons_3.png').convert('RGBA')).astype(np.float32)/255
sheets={2:np.zeros((1024,1024,4),np.float32),3:np.zeros((1024,1024,4),np.float32),4:np.zeros((1024,1024,4),np.float32)}
sheets[2][:256,:768]=old3[:256,:768]   # keep W1 tiers 33-35 pixel-exact (premult handled below)
# old3 is straight alpha: convert those cells to premult
sheets[2][:256,:768,:3]*=sheets[2][:256,:768,3:4]
rects={}
for tier,im in icons.items():
    i=tier-1; s=i//16; j=i%16
    w,h=im.size; sc=min((CELL-2*M)/w,(CELL-2*M)/h); nw,nh=max(1,round(w*sc)),max(1,round(h*sc))
    r=np.asarray(im.resize((nw,nh),Image.LANCZOS)).astype(np.float32)/255
    ox=(j%4)*CELL+(CELL-nw)//2; oy=(j//4)*CELL+(CELL-nh)//2
    sheets[s][oy:oy+nh,ox:ox+nw]=r
    rects[tier]=[ox-4,oy-4,nw+8,nh+8]
for s,a in sheets.items():
    a=np.clip(a,0,1); al=a[...,3:4]
    rgb=np.where(al>0.003,a[...,:3]/np.maximum(al,1e-4),0)
    Image.fromarray((np.dstack([np.clip(rgb,0,1),al[...,0]])*255+0.5).astype(np.uint8),'RGBA').save(f'WeaponIcons_{s+1}.png')
    im=Image.open(f'WeaponIcons_{s+1}.png'); bg=Image.new('RGBA',im.size,(30,34,60,255)); bg.alpha_composite(im); bg.convert('RGB').save(f'preview_{s+1}.jpg',quality=88)
json.dump(rects,open('rects2.json','w')); print(sorted(rects.items()))
