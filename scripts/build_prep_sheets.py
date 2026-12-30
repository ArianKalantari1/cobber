import csv
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether, ListFlowable, ListItem)
D="/home/user/cobber/docs/menu/prep-sheets/"
PW,PH=landscape(A4)
def esc(t): return t.replace("&","&amp;")
title=ParagraphStyle("t",fontName="Helvetica-Bold",fontSize=17,leading=21,spaceAfter=3)
note=ParagraphStyle("n",fontName="Helvetica",fontSize=9.5,leading=12.5,textColor=colors.HexColor("#444444"),spaceAfter=7)
cell=ParagraphStyle("c",fontName="Helvetica",fontSize=9.5,leading=12)
cellb=ParagraphStyle("cb",fontName="Helvetica-Bold",fontSize=9.5,leading=12)
head=ParagraphStyle("h",fontName="Helvetica-Bold",fontSize=9.5,leading=12,textColor=colors.white)
def footer(name):
    def f(c,doc):
        c.saveState(); c.setFont("Helvetica",8); c.setFillColor(colors.HexColor("#777777"))
        c.drawString(12*mm,7*mm,name); c.drawRightString(PW-12*mm,7*mm,f"Page {doc.page}"); c.restoreState()
    return f
TS=[("BACKGROUND",(0,0),(-1,0),colors.HexColor("#3a3a3a")),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#b5b5b5")),
    ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),("LEFTPADDING",(0,0),(-1,-1),5)]
# ---------------- batches: (name, makes, pour ml, keep, [(ingredient, amount)]) ----------------
B=[
("Summer Fling","about 11 drinks",65,"Fridge",[("Tequila","350 ml"),("Mezcal","150 ml"),("Floc de Gascogne BLANC (white, not the rouge)","100 ml"),("Agave","100 ml"),("Chilli bitters","10 ml")]),
("A Rosy Invitation","10 drinks",70,"Fridge",[("Watermelon & cucumber rum (house prep)","250 ml"),("Lillet Rosé","200 ml"),("Cointreau","150 ml"),("Absinthe","15 ml"),("Rose syrup (Monin)","30 ml"),("Sugar syrup 1:1","70 ml")]),
("Pisco Ma Chérie","6 drinks",100,"Ice well",[("Pisco","180 ml"),("Black pepper vodka (house prep)","60 ml"),("Elegante Medium sherry","210 ml"),("Strawberry shrub (house prep)","210 ml")]),
("Sangria Tinto syrup","10 serves",75,"Fridge",[("Spiced wine reduction (house prep)","350 ml"),("Brandy","100 ml"),("House vodka","100 ml"),("Aperol","50 ml"),("Guignolet Kirsch","150 ml"),("Angostura bitters","16 ml (20 dashes)"),("Potassium sorbate 10%","4 ml")]),
("Dirty Martini Spritz","10 drinks",60,"Fridge",[("Gin","200 ml"),("Vermouth bianco","225 ml"),("Olive brine (from the jar)","225 ml"),("Orange bitters","8 ml")]),
("House Gin Martini","10 drinks",70,"Fridge",[("Gin (2 Pound 10)","550 ml"),("Dry vermouth","100 ml"),("Manzanilla (or Fino sherry)","50 ml"),("Orange bitters","8 ml")]),
("House Vodka Martini","10 drinks",70,"Fridge",[("Vodka","550 ml"),("Italicus","75 ml"),("Dry vermouth","75 ml"),("Saline 20%","1 ml")]),
("Tomato Martini","10 drinks",70,"Fridge",[("Tomato gin (house prep)","525 ml"),("Tomato water (house prep)","100 ml"),("Artichoke vermouth","75 ml"),("Saline 20%","3 ml")]),
("Cornichon Gibson","10 drinks",70,"Fridge",[("Cornichon vodka (house prep)","490 ml"),("Yellow Chartreuse","50 ml"),("Dry vermouth","100 ml"),("Cornichon brine","50 ml"),("White wine vinegar","10 ml")]),
]
def batching():
    data=[[Paragraph(h,head) for h in ["Batch","Ingredient","Amount","Pour per drink","Keep"]]]
    st=list(TS); r=1
    for name,makes,pour,keep,items in B:
        for i,(ing,amt) in enumerate(items):
            data.append([[Paragraph(esc(name),cellb),Paragraph(makes,cell)] if i==0 else "",Paragraph(esc(ing),cell),Paragraph(amt,cell),
                         Paragraph(f"{pour} ml",cell) if i==0 else "",Paragraph(keep,cell) if i==0 else ""])
        n=len(items)
        for c in (0,3,4): st.append(("SPAN",(c,r),(c,r+n-1)))
        st.append(("LINEABOVE",(0,r),(-1,r),1.0,colors.HexColor("#555555"))); r+=n
    t=Table(data,colWidths=[52*mm,104*mm,32*mm,34*mm,32*mm],repeatRows=1); t.setStyle(TableStyle(st))
    story=[Paragraph("Batching Sheet",title),Paragraph("Measure everything into a clean bottle, cap, shake and label with the batch name and date. Then pour the \"pour per drink\" amount for each cocktail. House preps are on the prep instructions sheet.",note),t]
    SimpleDocTemplate(D+"batching-sheet.pdf",pagesize=landscape(A4),leftMargin=12*mm,rightMargin=12*mm,topMargin=11*mm,bottomMargin=13*mm,title="Batching Sheet").build(story,onFirstPage=footer("Batching Sheet"),onLaterPages=footer("Batching Sheet"))
    with open(D+"batch_700ml.csv","w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(["Batch","Makes","Ingredient","Amount","Pour_ml_per_drink","Keep"])
        for name,makes,pour,keep,items in B:
            for i,(ing,amt) in enumerate(items): w.writerow([name,makes if i==0 else "",ing,amt,pour if i==0 else "",keep if i==0 else ""])
# ---------------- specs ----------------
S=[
("A Rosy Invitation (A.R.I.)","70 ml A.R.I. batch + 15 ml lemon juice","Shake hard, double-strain. About 115 ml in the glass","Coupe","Edible flower","1.5"),
("Summer Fling","65 ml batch + 45 ml apricot purée + 15 ml lime juice","Shake hard and short (6-8 s), single-strain over fresh cubed ice","Rocks","Half chilli rim, dehydrated lemon or lime wheel","1.6"),
("Pisco Ma Chérie","100 ml batch, top with 75 ml soda","Pour the batch over cubes, top with soda","Tall glass","Dehydrated orange wheel, twist of black pepper","1.6"),
("Sangria Tinto","75 ml sangria syrup + 45 ml red wine (Cabernet Merlot)","Shake with ice (no orange slice), dump everything into the glass","Tall glass","Orange slice and mint dusted with cinnamon powder (like snow), straw","1.4"),
("Dirty Martini Spritz","60 ml batch, top with 60 ml sparkling + 30 ml soda","Build over cubed ice: batch, sparkling, soda. Lift once","Wine glass","3 olives on a pick","1.4"),
("House Gin Martini","70 ml batch","Stir over ice, strain. Dirty: 60 ml batch + 15 ml olive brine","Martini glass","Lemon twist or olive","1.9"),
("House Vodka Martini","70 ml batch","Stir over ice, strain","Martini glass","Lemon twist or olive","1.9"),
("Tomato Martini","70 ml batch","Stir over ice, strain","Martini glass","TBC","1.75"),
("Cornichon Gibson","70 ml batch","Stir over ice, strain","Martini glass","Cornichon on a pick","1.8"),
]
def specs():
    data=[[Paragraph(h,head) for h in ["Cocktail","Pour","Method","Glass","Garnish","Std drinks"]]]
    for row in S: data.append([Paragraph(esc(row[0]),cellb)]+[Paragraph(esc(x),cell) for x in row[1:]])
    t=Table(data,colWidths=[42*mm,62*mm,66*mm,26*mm,54*mm,20*mm],repeatRows=1); t.setStyle(TableStyle(TS+[("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    story=[Paragraph("Cocktail Specs",title),Paragraph("Everything a bartender grabs and pours. Batches are on the batching sheet, house preps on the prep instructions sheet. Standard drinks are estimates.",note),t]
    SimpleDocTemplate(D+"cocktail-specs.pdf",pagesize=landscape(A4),leftMargin=12*mm,rightMargin=12*mm,topMargin=11*mm,bottomMargin=13*mm,title="Cocktail Specs").build(story,onFirstPage=footer("Cocktail Specs"),onLaterPages=footer("Cocktail Specs"))
# ---------------- prep: (name, [(label, text)], need_label, need_items, [(label,text)] keeps, steps) ----------------
P=[
("Watermelon Jerky (for A Rosy Invitation)",[("You need:","watermelon flesh, rind off")],None,None,[("Keep:","freezer, in a sealed bag. Cut what you need and put the rest straight back.")],
 ["Cut the watermelon flesh into strips, 5 mm thick.","Lay the strips on the dehydrator trays, not touching.","Dehydrate at 60 °C for 16 hours, until dry and leathery with no wet patches."]),
("Watermelon & Cucumber Rum (for A Rosy Invitation)",[("Makes:","close to 500 ml (2 A.R.I. batches at 250 ml)")],"You need:",["500 ml white rum","75 g watermelon jerky","20 g cucumber, peeled and sliced thin"],[("Keep:","cool room")],
 ["Put the rum and the jerky in the blender. Blitz until it turns pink (about 5 s, a little longer if it is still pale).","Pour into a jar. Add the cucumber slices. Cap it. Leave it at room temperature, out of direct sun.","Taste at 12 hours. Strain when it is pink, with strong watermelon and a note of cucumber (24 hours at the latest).","Take the cucumber out. Strain the rum through a sieve, pressing the pulp through with a spoon.","Bottle, filled to the top. Label with the date."]),
("Sugar Syrup 1:1 (for A Rosy Invitation)",[("Makes:","about 1.6 L")],"You need:",["1 kg white sugar","1 L warm water"],[("Keep:","fridge")],
 ["Stir the sugar into the warm water until fully dissolved.","Cool, bottle and label with the date."]),
("Apricot Purée (for Summer Fling)",[("Makes:","about 600-650 ml (about 14 drinks)")],"You need:",["480 g canned apricot halves (from an 825 g can)","170 g can syrup (half)","6 g malic acid","3 g citric acid","1 g salt","5 ml potassium sorbate 10%"],[("Keep:","airtight container in the fridge, 10 days. Freeze in 300 ml bags. During service, keep it in an esky with ice up to the neck.")],
 ["Put everything in the blender.","Blend on high for 1 min. Do not sieve."]),
("Black Pepper Vodka (for Pisco Ma Chérie)",[("Makes:","about 95 ml (60 ml per batch)")],"You need:",["100 ml vodka","5 g black peppercorns, coarsely cracked"],[("Keep:","cool room")],
 ["Put the vodka and the pepper in a jar. Cap it. Keep it in the cool room.","STRAIN AT 12 hours (never past 24 hours).","Strain. Bottle in an amber bottle, filled to the top. Label."]),
("Strawberry Shrub (for Pisco Ma Chérie)","SHRUB",None,None,None,
 ["Day 1: open the bag of frozen strawberries and pour in both sugars (600 g in total). Seal it, or tip everything into a container. Keep it in the cool room for 24 hours or more.","Massage the bag gently every now and then.","Day 2: strain. Squeeze the strawberries a little to get the juice out. Measure the juice.","Add the vinegar, citric acid, malic acid, saline and sorbate for the measured volume. Whisk until dissolved.","Taste: 15 ml shrub + 45 ml soda should taste like bright strawberry soda.","Bottle, filled to the top. Label with the date. Rest 2 days before use."]),
("Spiced Wine Reduction (for Sangria Tinto)",[("Makes:","measure it after straining (from 3 L wine). 350 ml per syrup batch.")],"You need:",["3 L red wine","peel and juice of 2 oranges","8 cloves","3 cinnamon sticks","a little grated nutmeg","2 star anise","a tiny pinch of salt","2 jars (670 g) Morello cherries, drained; keep the juice","750 g sugar","10 g citric acid + 5 g malic acid"],[("Keep:","fridge, labelled with the date")],
 ["Put the wine, orange peel and juice, cloves, cinnamon, nutmeg, star anise, salt and the drained cherries in a pot.","Simmer uncovered until it has reduced to about half.","Take it off the heat. Stir in the sugar and the citric and malic acid until dissolved, then add the cherry juice. No more heat, so it keeps a fresh cherry flavour.","Leave it in the cool room overnight to cool down.","Strain into a jug, gently pressing the cherries with a ladle.","Measure, bottle, label with the date and keep in the fridge. See the photo guide."]),
("Tomato Gin (for Tomato Martini)",[("Makes:","about one 10-drink batch (525 ml)")],"You need:",["600 ml gin","160 g dry-packed sun-dried tomatoes (not in oil), cut small","optional: a sprig of rosemary for the last 2 hours"],[("Keep:","cool room")],
 ["Put the gin and the tomatoes in a jar. Cap it. Leave it at room temperature and shake it once a day.","Taste at 24 hours.","STRAIN AT 48 hours (or at 24 hours if the tomato is already strong). Optional: add the rosemary for the last 2 hours only.","Strain, pressing the tomatoes hard in the sieve. Bottle and label."]),
("Tomato Water (for Tomato Martini)",[("Makes:","depends on the tomatoes. 100 ml per batch.")],"You need:",["fresh ripe tomatoes"],[("Keep:","fridge 2-3 days, or freeze in 100 ml bags (one bag per batch)")],
 ["Blitz the tomatoes.","Fine strain.","Use 100 ml in the batch. Freeze the rest in 100 ml bags, labelled with the date."]),
("Cornichon Vodka (for Cornichon Gibson)",[("Makes:","about 675 ml (enough for one 490 ml batch)")],"You need:",["450 ml vodka","96 g cornichons, lightly crushed","1.5 g mustard seeds, lightly cracked","225 ml plain vodka (added after straining)"],[("Keep:","cool room, about 4 weeks")],
 ["Lightly crush the cornichons.","Put the 450 ml vodka, the cornichons and the mustard seeds in a jar. Cap it. Keep it in the cool room.","STRAIN AT 24 hours. Taste: tangy, not harshly acidic.","Add the 225 ml plain vodka. Bottle and label."]),
("20% Saline",[("Makes:","100 ml")],"You need:",["20 g salt","water, up to 100 ml"],[("Keep:","fridge, months")],
 ["Dissolve the salt in a little water.","Top up to 100 ml. Bottle in a squeeze bottle and label.","1 ml = 0.2 g salt."]),
("Potassium Sorbate 10%",[("Makes:","100 ml")],"You need:",["10 g potassium sorbate","water, up to 100 ml"],[("Keep:","fridge, months")],
 ["Dissolve the sorbate in about 80 ml water.","Top up to 100 ml. Bottle and label.","1 ml = 0.1 g."]),
]
h3=ParagraphStyle("h3",fontName="Helvetica-Bold",fontSize=11.5,leading=14,spaceBefore=9,spaceAfter=2,keepWithNext=1)
body=ParagraphStyle("b",fontName="Helvetica",fontSize=9.6,leading=12.4,spaceAfter=2)
def ul(items): return ListFlowable([ListItem(Paragraph(esc(i),body),leftIndent=12) for i in items],bulletType="bullet",start="•",leftIndent=12,bulletFontSize=8)
def ol(items): return ListFlowable([ListItem(Paragraph(esc(i),body),leftIndent=14) for i in items],bulletType="1",bulletFormat="%s.",leftIndent=14,bulletFontName="Helvetica",bulletFontSize=9.6)
def prep():
    story=[Paragraph("Prep Instructions",title),Paragraph("Simple steps for each house prep. Label everything with the name and the date.",note)]
    for name,top,nl,ni,keeps,steps in P:
        blk=[Paragraph(esc(name),h3)]
        if top=="SHRUB":
            blk+=[Paragraph("<b>Makes:</b> about 800 ml (depends on how much juice you get)",body),Paragraph("<b>Day 1, you need:</b>",body),
                  ul(["1 kg frozen strawberries (one bag)","400 g white sugar","200 g demerara or brown sugar"]),
                  Paragraph("<b>Day 2, for every 100 ml of strained juice:</b>",body),
                  ul(["12 ml sherry vinegar","2 g citric acid","1 g malic acid","0.5 ml 20% saline","0.5 ml potassium sorbate 10%"]),Paragraph("<b>Keep:</b> fridge, 4 weeks",body)]
        else:
            for k,v in top: blk.append(Paragraph(f"<b>{k}</b> {esc(v)}",body))
            if nl: blk+=[Paragraph(f"<b>{nl}</b>",body),ul(ni)]
            for k,v in (keeps or []): blk.append(Paragraph(f"<b>{k}</b> {esc(v)}",body))
        blk+=[Spacer(1,3),ol(steps)]
        story.append(KeepTogether(blk))
    colw=(PW-24*mm-8*mm)/2
    frames=[Frame(12*mm,13*mm,colw,PH-30*mm,id="l",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),
            Frame(12*mm+colw+8*mm,13*mm,colw,PH-30*mm,id="r",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)]
    doc=BaseDocTemplate(D+"prep-instructions.pdf",pagesize=landscape(A4),title="Prep Instructions")
    doc.addPageTemplates([PageTemplate(id="two",frames=frames,onPage=footer("Prep Instructions"))]); doc.build(story)
batching(); specs(); prep(); print("ok")
