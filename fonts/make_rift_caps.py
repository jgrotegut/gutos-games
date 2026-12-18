# Builds rift-caps.ttf from Rift Rogue's own letter shapes (needs fonttools). (c) 2026 GUTOS LLC
import sys,re,ast
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
src=open(__import__('os').path.expanduser('~')+'/Documents/RiftRogue/art-pipeline/scripts/pixelui.py').read()
G=ast.literal_eval(src[src.index('GLYPHS = {')+9:src.index('\n}\n',src.index('GLYPHS = {'))+2])
src=open(__import__('os').path.expanduser('~')+'/Documents/RiftRogue/game/tools/make_pixel_font.py').read()
i=src.index('EXTRA = {'); body=src[i+8:src.index('\n}\n',i)+2]; G.update(ast.literal_eval(body[body.index('{'):]))
P=100; names=['.notdef']; cmap={}; glyf={'.notdef':TTGlyphPen(None).glyph()}; adv={'.notdef':(500,0)}
for c,r in G.items():
    n='uni%04X'%ord(c); names.append(n); cmap[ord(c)]=n
    if c.isalpha(): cmap[ord(c.lower())]=n
    pen=TTGlyphPen(None); xs=[]
    if c!=' ':
        for y,row in enumerate(r.split()):
            for m in re.finditer('1+',row):
                x0,x1=m.start()*P,m.end()*P; y1=(7-y)*P; y0=y1-P-(4 if y<6 else 0); xs.append(x0)
                pen.moveTo((x0,y0)); pen.lineTo((x0,y1)); pen.lineTo((x1,y1)); pen.lineTo((x1,y0)); pen.closePath()
    glyf[n]=pen.glyph(); adv[n]=((5 if c==' ' else 7)*P, min(xs) if xs else 0)
fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(names); fb.setupCharacterMap(cmap); fb.setupGlyf(glyf); fb.setupHorizontalMetrics(adv)
fb.setupHorizontalHeader(ascent=850,descent=-150); fb.setupNameTable({'familyName':'Rift Caps','styleName':'Regular','copyright':'(c) 2026 GUTOS LLC'})
fb.setupOS2(sTypoAscender=850,sTypoDescender=-150,usWinAscent=850,usWinDescent=150); fb.setupPost(); fb.save(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'rift-caps.ttf'))
