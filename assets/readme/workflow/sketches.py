"""ParaInk spot illustrations in local coordinates, centred at (0, 0)."""
from xml.etree.ElementTree import SubElement


def group(g, transform):
    return SubElement(g, "g", transform=transform)


def assess(d,g):
    # Alternatives for a brief: words, an image or a small branching workflow.
    ref = group(g,"translate(15 -16) rotate(8)")
    d.pen(ref,"M-25 -21 Q0 -22 28 -21 Q31 -21 31 -18 L31 17 Q30 20 27 20 "
              "Q1 21 -24 20 Q-27 20 -27 17 L-27 -18 Q-27 -21 -25 -21Z",fill="sheet")
    d.dot(ref,15,-9,5.1,"gold","amber",1.4)
    d.pen(ref,"M-22 14 L-8 -6 Q-7 -8 -5 -6 L3 5 L9 0 Q11 -2 13 1 L25 14 Q1 15 -22 14Z",
          "greenInk",1.8,"leafLight")
    d.pen(g,"M-42 -18 Q-19 -19 -2 -18 Q7 -18 7 -10 L7 7 Q7 15 -2 15 "
            "L-20 15 L-34 27 L-32 15 L-43 15 Q-51 15 -51 6 L-51 -10 Q-51 -18 -42 -18Z",
          fill="sheet")
    d.pen(g,"M-42 -7 Q-25 -8 -4 -7 M-42 3 Q-31 2 -17 3","blueInk",2.3)
    d.pen(g,"M5 26 Q21 26 21 19 Q21 15 32 15 M17 25 Q21 26 21 31 Q21 36 32 35",
          "greenInk",1.9)
    for x,y in [(1,26),(38,15),(38,35)]:
        d.pen(g,f"M{x-6} {y-4} q6 -.5 12 0 v8 q-6 .4 -12 0 Z","greenInk",1.85,"leafLight")


def complete(d,g):
    g=group(g,"scale(.96)")
    pad=group(g,"translate(-7 3) rotate(-5)")
    d.pen(pad,"M-27 -38 Q-34 -38 -34 -32 Q-35 0 -34 33 Q-34 39 -28 39 "
              "Q-1 40 26 39 Q32 39 32 33 Q33 -3 32 -32 Q32 -38 25 -38Z",fill="shade")
    d.pen(pad,"M-28 -32 Q0 -33 26 -32 L26 32 Q-3 33 -28 32Z","ink",1.7,"sheet")
    d.pen(pad,"M-15 -29 L-15 -39 L-7 -39 C-7 -49 5 -49 5 -39 L13 -39 L13 -29 Q-1 -28 -15 -29Z",
          fill="water")
    for y in (-15,0,15):
        d.pen(pad,f"M-20 {y-4} q5 -.35 10 0 v10 h-10Z","edge",1.5)
        if y < 15:
            d.pen(pad,f"M-20 {y} l4 4 q4 -6 10 -11","greenInk",2.9)
        d.pen(pad,f"M-2 {y+1} q9 -1 {19 if y<15 else 10} 0","edge",1.95)
    pencil=group(g,"translate(3 21) rotate(38)")
    d.pen(pencil,"M0 0 L-6 -14 Q-6.6 -34 -6 -60 L6 -60 Q6.5 -35 6 -14Z",fill="gold")
    d.pen(pencil,"M-6 -14 L6 -14 L0 0 Z","ink",1.75,"sheet")
    d.pen(pencil,"M-6 -54 v-7 q0 -3 3 -3 h6 q3 0 3 3 v7Z","ink",1.8,"coral")
    d.pen(pencil,"M0 -48 Q-.4 -32 0 -20","amber",1.45)
    d.pen(pencil,"M-2 -5 L0 0 L2 -5Z","ink",1.2,"ink")


def leaf(d,g):
    # The same specimen progresses from Bézier construction to preview and inspection.
    d.pen(g,"M-29 24 C-38 -10 -12 -31 30 -30 C30 3 15 32 -29 24Z","ink",2.25,"leaf")
    d.pen(g,"M-29 24 Q-3 6 30 -30 C30 3 15 32 -29 24Z","ink",1.7,"leafLight")
    d.pen(g,"M-38 31 Q-1 6 19 -18 M-14 12 Q-17 2 -13 -9 M-1 1 Q-3 -6 1 -18 "
            "M-14 12 Q-4 14 7 11 M-1 1 Q9 2 16 -2","greenInk",2.15)


def design(d,g):
    # Control handles use the endpoints and control points of the first cubic.
    sketch=group(g,"translate(-5 2) scale(.96)")
    leaf(d,sketch)
    d.pen(sketch,"M-29 24 L-38 -10 M30 -30 L-12 -31","blueInk",1.8)
    for x,y in [(-38,-10),(-12,-31)]:
        d.dot(sketch,x,y,3.1,"sheet","blueInk",1.8)
    for x,y in [(-29,24),(30,-30)]:
        d.pen(sketch,f"M{x-4} {y-4} h8 v8 h-8Z","blueInk",1.85,"sheet")
    nib=group(g,"translate(17 27) rotate(38)")
    d.pen(nib,"M0 0 Q-5 -11 -13 -17 L-8 -39 L8 -39 L13 -17 Q5 -11 0 0Z",fill="gold")
    d.pen(nib,"M0 0 L0 -18","ink",1.8)
    d.dot(nib,0,-18,2.7,"sheet","ink",1.75)
    d.pen(nib,"M-11 -39 Q1 -40 11 -39 L11 -32 Q1 -31 -11 -32Z",fill="water")


def render(d,g):
    d.pen(g,"M-42 -35 Q-5 -36 43 -35 Q50 -35 50 -28 Q51 -5 50 28 Q50 35 42 35 "
            "Q-3 34 -42 35 Q-50 35 -50 28 L-50 -28 Q-50 -35 -42 -35Z",fill="sheet")
    d.pen(g,"M-50 -21 V-28 Q-50 -35 -42 -35 Q-2 -36 43 -35 Q50 -35 50 -28 V-21 Q1 -22 -50 -21Z",
          "ink",1.95,"shade")
    for x in (-41,-34,-27):
        d.dot(g,x,-28,1.82,"blueInk")
    d.pen(g,"M-5 -21 Q-6 2 -5 34","edge",1.6)
    d.pen(g,"M-35 -7 L-43 0 L-35 6 M-20 -7 L-12 0 L-20 6 M-25 -10 L-30 10","blueInk",2.25)
    d.pen(g,"M-41 18 Q-28 17 -16 18 M-41 24 Q-35 23 -26 24","edge",1.7)
    leaf(d,group(g,"translate(24 8) scale(.62)"))


def critique(d,g):
    plate=group(g,"translate(-9 -1) rotate(-5)")
    d.pen(plate,"M-34 -35 Q-4 -36 33 -35 L33 34 Q3 35 -34 34Z",fill="sheet")
    leaf(d,group(plate,"translate(1 0) scale(.80)"))
    # The loupe magnifies the same leaf around its centre.
    x,y=3,-3
    clip=SubElement(d.defs,"clipPath",id="lens")
    d.dot(clip,x,y,25,"sheet")
    glass=SubElement(g,"g",{"clip-path":"url(#lens)"})
    d.dot(glass,x,y,25,"sheet")
    leaf(d,group(glass,"translate(3 -3) scale(1.47) translate(-12 2) rotate(-5) translate(1 0) scale(.80)"))
    d.pen(g,"M24 13 L49 34 Q53 39 46 43 Q44 44 41 41 L17 20Z",fill="gold")
    d.dot(g,x,y,26,"none","ink",5.5)
    d.dot(g,x,y,26,"none","water",2.3)
    d.pen(g,"M-15 -9 Q-13 -17 -4 -20","sheet",2.6)


def deliver(d,g):
    d.pen(g,"M-44 31 Q-47 4 -48 -20 Q-48 -25 -42 -25 L-17 -25 L-10 -18 L37 -18 "
            "Q42 -18 42 -12 L40 33Z",fill="gold")
    for x,y,angle,tone in [(-10,-12,-9,"shade"),(7,-14,5,"sheet")]:
        doc=group(g,f"translate({x} {y}) rotate({angle})")
        d.pen(doc,"M-26 -29 Q-2 -30 13 -29 L26 -16 L26 29 L-26 29Z","ink",1.95,tone)
        d.pen(doc,"M13 -29 L13 -16 L26 -16","ink",1.65)
    d.text(g,6,-15,"SVG",18.5,"blueInk",True)
    d.pen(g,"M-44 31 Q-41 11 -38 -1 Q-37 -6 -30 -6 Q5 -7 45 -6 Q51 -6 49 0 L42 31 "
            "Q41 37 34 37 Q-1 38 -38 37 Q-45 37 -44 31Z",fill="gold")
    d.pen(g,"M-7 16 l7 7 q6 -9 16 -18","ink",3.25)


ICONS = (assess, complete, design, render, critique, deliver)
