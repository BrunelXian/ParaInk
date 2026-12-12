"""Rebuild all Workflow SVG and PNG files with python render.py.

Python 3.9+, Pillow, websocket-client and Chrome/Edge (or PARAINK_BROWSER).
Only when adding Chinese characters: use fontTools and --wenkai PATH_TO_TTF
with LXGW WenKai Regular 1.530. Licensed web fonts are included.
"""
import argparse
import base64
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from export_png import export
from sketches import ICONS, group

ROOT = Path(__file__).resolve().parent
FONTS = ROOT / "fonts"


def node(parent, tag, **attrs):
    return ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k,v in attrs.items()})


class Drawing:
    def __init__(self, cfg, lang, theme, mobile):
        self.p = cfg["themes"][theme]
        self.lang = lang
        self.msg = cfg[lang]
        self.fonts = cfg["fonts"]
        self.size = cfg["typography"]
        self.layout = l = cfg["layout"]
        self.canvas = (l["narrowWidth"],l["narrowHeight"]) if mobile else (l["width"],l["height"])
        self.mobile = mobile
        w,h = self.canvas
        self.root = ET.Element("svg", {
            "xmlns":"http://www.w3.org/2000/svg", "width":str(w), "height":str(h),
            "viewBox":f"0 0 {w} {h}", "lang":lang, "xml:lang":lang,
            "role":"img", "aria-labelledby":"title desc"
        })
        node(self.root,"title",id="title").text = self.msg["title"]
        node(self.root,"desc",id="desc").text = self.msg["desc"]
        self.defs = node(self.root,"defs")
        notices=[]
        for key,(family,weight,filename,license_name) in self.fonts.items():
            if key=="han" and lang=="en":
                continue
            fmt = filename.split(".")[-1]
            data = base64.b64encode((FONTS/filename).read_bytes()).decode("ascii")
            node(self.defs,"style").text = (
                f"@font-face{{font-family:'{family}';font-weight:{weight};"
                f"src:url(data:font/{fmt};base64,{data}) format('{fmt}')}}")
            notices.append((FONTS/license_name).read_text(encoding="utf-8"))
        node(self.root,"metadata").text = "\n".join(notices)
        node(self.root,"rect",width=w,height=h,fill=self.p["paper"])

    def text(self,g,x,y,words,size,ink="ink",display=False):
        family, weight, *_ = self.fonts["display" if display else "body"]
        faces = [family]
        if not words.isascii() and self.lang=="zh-CN":
            faces = [self.fonts["han"][0], self.fonts["body"][0]]
            weight = 400
        stack = ", ".join(f"'{face}'" for face in faces) + ", sans-serif"
        node(g,"text",x=x,y=y,fill=self.p[ink],font_family=stack,
             font_weight=weight,font_size=size,text_anchor="middle").text=words

    def pen(self,g,path,ink="ink",width=2.25,fill="none",**attrs):
        return node(g,"path",d=path,stroke=self.p[ink],stroke_width=width,
                    fill=self.p.get(fill,fill),stroke_linejoin="round",stroke_linecap="round",**attrs)

    def dot(self,g,x,y,r,fill,line="none",width=0):
        node(g,"circle",cx=x,cy=y,r=r,fill=self.p.get(fill,fill),
             stroke=self.p.get(line,line),stroke_width=width)


def frame(d,g,k):
    w,h=d.layout["card"]
    # Each edge has a fixed, small bow. Neighbouring cards keep the same anchors.
    a,b,c = [(1,-1.6,1.1),(-1.5,1.25,-1),(1.4,1.2,-1.3),(-1.2,-1.4,1.6),
             (1.3,-1.2,1.2),(-1,1.6,-1.45)][k]
    shape=(f"M16 0 Q{w*.46} {a*1.4} {w-17} 0 Q{w} 0 {w} 17 "
           f"C{w+b} {h*.4} {w-b} {h*.67} {w} {h-18} Q{w} {h} {w-17} {h} "
           f"Q{w*.58} {h+c*1.5} 17 {h} Q0 {h} 0 {h-17} "
           f"C{-a} {h*.68} {c} {h*.31} 0 17 Q0 0 16 0Z")
    d.pen(g,shape,"ink",2.15,("blue","green")[k%2])
    ring=group(g,f"translate(22 22) rotate({[2,-5,4,-4,2,-3][k]})")
    d.pen(ring,"M-1 -13 C7 -13.5 13 -8 12.9 0 C13 8 7 13.4 0 13.2 "
          "C-8 13 -13 8 -13 0 C-13.3 -8 -8 -13 0 -13", "ink",1.75,"paper")
    d.text(g,22,28.2,str(k+1),d.size["number"],"ink",True)


def card(d,k,cx,y):
    l=d.layout
    w,h=l["card"]
    title,*lines=d.msg["cards"][k]
    g=node(d.root,"g",id=ICONS[k].__name__,role="group",
           aria_label=f"{k+1}. {title}. "+(" " if d.lang=="en" else "").join(lines),
           transform=f"translate({cx-w/2} {y})")
    frame(d,g,k)
    zh = d.lang=="zh-CN"
    d.text(g,w/2,l["nameY"],title,d.size["zhHeading" if zh else "heading"],"ink",True)
    art=group(g,f"translate({w/2} {l['iconY']})")
    art.set("aria-hidden","true")
    ICONS[k](d,art)
    for i,line in enumerate(lines):
        d.text(g,w/2,l["captionY"]+i*l["leading"],line,d.size["zhCaption" if zh else "caption"],"body")


def arrow(d,g,x,y,angle):
    # The stocky forward arrows stay distinct from the fine, optional return.
    a=group(g,f"translate({x} {y}) rotate({angle})")
    d.pen(a,"M-12 -2 Q-4 -2.8 2 -2.3 L1.7 -7.4 Q7 -4.4 12 0 "
           "Q7 4.2 1.6 7.2 L2 2.4 Q-5 2 -12 2.6Z","ink",1.3,"ink")


def route(d,positions):
    l=d.layout
    w,h=l["card"]
    main=node(d.root,"g",id="forward",aria_hidden="true")
    for (x,y),(u,v) in zip(positions,positions[1:]):
        if v==y:
            arrow(d,main,(x+u)/2,y+l["iconY"],0 if x<u else 180)
        else:
            # Keep the descent to Render separate from the incoming revision arrow.
            a=x+w*.255
            # Draw the long down arrow in one stroke without a joint in its shaft.
            drop=group(main,f"translate({a} {y+h+7})")
            length=l["narrowGap"]-14
            d.pen(drop,f"M-2.3 0 Q-1.6 {length/2} -2.2 {length-11} h-5.4 "
                  f"L0 {length} L7.6 {length-11} H2.3 Q3 {length/2} 2.2 0 Z",
                  "ink",1.3,"ink")
    design,top=positions[2]
    review,base=positions[4]
    loop=node(d.root,"g",id="optional-revision",data_from="critique",data_to="design")
    y=top+h
    dash={"stroke_dasharray":"6 5"}
    size=d.size["return"]
    if d.mobile:
        end=design-w*.255
        mid=(base+y)/2
        d.pen(loop,f"M{review} {base-5} C{review} {mid-17} {end} {mid+20} {end} {y+5}",
              "violet",2.65,**dash)
        label_x=review-(89 if d.lang=="en" else 66)
        d.text(loop,label_x,mid+6,d.msg["loop"],size,"violet",True)
    else:
        end=design
        mid=(end+review)/2
        depth=y+37
        space=71 if d.lang=="en" else 54
        d.pen(loop,f"M{review} {y+4} Q{review} {depth+1} {review-31} {depth} "
              f"Q{review-55} {depth-1} {mid+space+10} {depth}","violet",2.3,**dash)
        d.pen(loop,f"M{mid-space-10} {depth} Q{end+67} {depth+1.3} {end+31} {depth} "
              f"Q{end} {depth} {end} {y+5}","violet",2.3,**dash)
        d.text(loop,mid,depth+6.7,d.msg["loop"],size,"violet",True)
    d.pen(loop,f"M{end-6} {y+15} Q{end-2} {y+10} {end} {y+5} Q{end+2} {y+10} {end+6} {y+15}",
          "violet",2.65)


def draw(cfg,lang,theme,mobile):
    d=Drawing(cfg,lang,theme,mobile)
    l=d.layout
    w,h=l["card"]
    positions=[]
    for k in range(6):
        lower=mobile and k>=3
        x=l["margin"]+w/2+l["pitch"]*(5-k if lower else k)
        y=l["margin"]+(h+l["narrowGap"] if lower else 0)
        positions.append((x,y))
        card(d,k,x,y)
    route(d,positions)
    stem="workflow"+("-mobile" if mobile else "")+("-zh-CN" if lang=="zh-CN" else "")
    if theme=="dark" or lang=="zh-CN":
        stem+="-"+theme
    path=ROOT.parent/(stem+".svg")
    svg=ET.tostring(d.root,encoding="utf-8",xml_declaration=True)
    path.write_bytes(svg.replace(b"\r\n",b"\n")+b"\n")
    print(path.name,flush=True)
    export(path,d.canvas,l["pngScale"])


def subset_wenkai(cfg,path):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    text=json.dumps(cfg["zh-CN"],ensure_ascii=False)
    glyphs={ord(ch) for ch in text if ord(ch)>127}
    with TTFont(path,recalcTimestamp=False) as face:
        if glyphs-set(face.getBestCmap()):
            raise ValueError("Missing characters in the supplied WenKai font")
        subsetter=subset.Subsetter()
        subsetter.populate(unicodes=glyphs)
        subsetter.subset(face)
        face.flavor="woff"
        face.save(FONTS/cfg["fonts"]["han"][2])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wenkai",type=Path)
    args=parser.parse_args()
    cfg=json.loads((ROOT/"figure.json").read_text(encoding="utf-8"))
    if args.wenkai:
        subset_wenkai(cfg,args.wenkai)
    for mobile in (False,True):
        for theme in cfg["themes"]:
            for lang in ("en","zh-CN"):
                draw(cfg,lang,theme,mobile)
