"""Original ELEPHAN pastel elephant artwork; no third-party source images."""
from pathlib import Path
import json, math, hashlib, random
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
W,H=1080,1350
PALETTE=["#FAF5EB","#EAD9C5","#D9CBE8","#EBCBD0","#F1E4CD"]
INK="#514457"
GOLD="#B29359"
FONT="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF="/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
def font(n,bold=False,serif=False):
    return ImageFont.truetype(SERIF if serif else BOLD if bold else FONT,n,index=0)
def wrap(d,s,f,w):
    lines=[]
    for part in s.split("\n"):
        line=""
        for c in part:
            if line and d.textlength(line+c,font=f)>w:
                lines.append(line);line=c
            else:line+=c
        if line:lines.append(line)
    return lines
def textblock(d,s,cx,cy,w,h,large=80,small=35,bold=False,serif=False,color=INK):
    for n in range(large,small-1,-1):
        f=font(n,bold,serif);lines=wrap(d,s,f,w);step=int(n*1.52)
        if len(lines)*step<=h:
            y=cy-(len(lines)*step)/2
            for line in lines:
                d.text((cx,y),line,font=f,fill=color,anchor="mt")
                y+=step
            return
    raise ValueError("text does not fit: "+s)
def star(d,x,y,r,fill=GOLD):
    d.polygon([(x,y-r),(x+r*.22,y-r*.22),(x+r,y),(x+r*.22,y+r*.22),(x,y+r),(x-r*.22,y+r*.22),(x-r,y),(x-r*.22,y-r*.22)],fill=fill)
def elephant(d,cx,cy,s=1,color="#D8CBE3"):
    def box(a,b,c,e):return (round(cx+a*s),round(cy+b*s),round(cx+c*s),round(cy+e*s))
    def ell(a,b,c,e,fill,outline=None,width=1):d.ellipse(box(a,b,c,e),fill=fill,outline=outline,width=max(1,round(width*s)))
    # Own rounded mascot: side-facing body, ears, curled trunk, small gold forehead mark.
    ell(-148,-90,84,108,color);ell(-113,49,-53,144,color);ell(-6,49,48,144,color)
    ell(-28,-130,141,42,color)
    ell(-54,-113,65,18,"#EBCBD0")
    ell(-35,-89,44,-4,color)
    pts=[(111,-19),(125,13),(129,56),(116,85),(95,95),(76,82),(76,65),(86,56)]
    d.line([(round(cx+x*s),round(cy+y*s)) for x,y in pts],fill=color,width=max(1,round(34*s)),joint="curve")
    ell(70,46,102,78,color)
    ell(86,-74,99,-60,INK);ell(91,-73,95,-69,"#FFFFFF")
    ell(92,-47,113,-35,"#E4B1BE")
    star(d,cx+51*s,cy-111*s,12*s)
    d.arc(box(-166,-38,-124,22),95,300,fill=INK,width=max(1,round(3*s)))
def moon(d,x,y,r,background,fill=GOLD):
    d.ellipse((x-r,y-r,x+r,y+r),fill=fill)
    d.ellipse((x-r*.35,y-r*1.15,x+r*1.15,y+r*.45),fill=background)
def symbol(d,x,y,r,n,bg):
    if n%3==0:moon(d,x,y,r,bg)
    elif n%3==1:
        for k in range(5):
            a=k*math.tau/5-math.pi/2
            xx=x+math.cos(a)*r*.44;yy=y+math.sin(a)*r*.44
            d.ellipse((xx-r*.42,yy-r*.42,xx+r*.42,yy+r*.42),fill="#EBCBD0",outline=GOLD,width=2)
        d.ellipse((x-r*.2,y-r*.2,x+r*.2,y+r*.2),fill=GOLD)
    else:star(d,x,y,r)
def render(p,n):
    seed=int(hashlib.sha256((p["date"]+p["time"]).encode()).hexdigest()[:8],16)
    rng=random.Random(seed+n); bg=PALETTE[(seed+n)%len(PALETTE)]
    im=Image.new("RGB",(W,H),bg);d=ImageDraw.Draw(im)
    d.ellipse((-280,-260,440,450),fill="#F9EFE7")
    d.ellipse((760,950,1410,1620),fill="#EBDDEB")
    d.rounded_rectangle((47,47,1033,1303),radius=42,outline=GOLD,width=3)
    d.rounded_rectangle((66,66,1014,1284),radius=34,outline="#FDFBF6",width=2)
    for i in range(15):
        x=rng.choice([rng.randrange(84,170),rng.randrange(910,995)])
        y=rng.randrange(190,1190);star(d,x,y,rng.randrange(7,17),"#C6A772")
    d.text((540,105),"E L E P H A N",font=font(30,serif=True),fill=INK,anchor="mt")
    d.line((400,162,680,162),fill=GOLD,width=2)
    d.text((540,1220),f"{p['date'][5:].replace('-','/')}   •   {n}/5",font=font(26),fill=INK,anchor="mt")
    option_lines=p["slides"][1].split("\n")[1:]
    choice=len(option_lines)==3 and all(line.startswith(f"{label}｜") for label,line in zip("ABC",option_lines))
    if n==1:
        textblock(d,p["slides"][0],540,393,820,410,81,40,True,True)
        d.ellipse((328,690,752,1114),fill="#FFFBF4",outline=GOLD,width=3)
        moon(d,674,755,45,"#FFFBF4")
        elephant(d,525,910,1.14)
        star(d,387,765,27);star(d,695,1030,21)
        d.text((540,1155),"小さな占いの時間",font=font(31),fill=INK,anchor="mt")
    elif choice and n==2:
        textblock(d,"直感で選んでね",540,295,820,160,70,45,True,True)
        for j,opt in enumerate(option_lines):
            x=255+285*j
            d.rounded_rectangle((x-124,462,x+124,895),radius=34,fill="#FFFCF5",outline=GOLD,width=3)
            symbol(d,x,613,50,j,"#FFFCF5")
            elephant(d,x,752,.48,["#D9CBE8","#E7C4CB","#DCC8A9"][j])
            textblock(d,opt,x,850,225,78,32,24,True)
        d.text((540,1045),"次のページで結果をチェック",font=font(34),fill=INK,anchor="mt")
    else:
        d.rounded_rectangle((150,255,930,938),radius=66,fill="#FFFCF5",outline=GOLD,width=3)
        symbol(d,540,350,43,n,"#FFFCF5")
        textblock(d,p["slides"][n-1],540,608,690,430,70,34,True,True)
        elephant(d,540,1057,.69,["#D9CBE8","#EBCBD0","#DCC8A9"][(seed+n)%3])
    return im
def main():
    posts=json.loads((ROOT/"pivot-posts.json").read_text(encoding="utf-8"))
    assert len(posts)==len({(p["date"],p["time"]) for p in posts})
    for p in posts:
        assert len(p["slides"])==5
        folder=ROOT/"generated"/"elephant-v1"/p["date"]/p["time"].replace(":","")
        folder.mkdir(parents=True,exist_ok=True)
        for n in range(1,6):
            path=folder/f"{n:02d}.jpg"
            render(p,n).save(path,quality=94,optimize=True,subsampling=0)
            with Image.open(path) as im:
                assert im.size==(W,H) and im.format=="JPEG"
        print("VERIFIED",p["date"],p["time"],"5/5",flush=True)
if __name__=="__main__":main()
