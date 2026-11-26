import random, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, DataBarRule
random.seed(7)
regions={"North":["N1","N2","N3"],"South":["S1","S2"],"East":["E1","E2","E3"],"West":["W1","W2"]}
mgr_first=["Manager"]
types=["Mall","Street","Express","Franchise"];bands=["A","B","C"]
stores=[]
i=1
for rg,areas in regions.items():
    for a in areas:
        for k in range(random.randint(5,8)):
            t=random.choice(types);b=random.choice(bands)
            base={"A":120,"B":80,"C":50}[b]
            row=[f"ST-{i:03d}",f"Store {i:03d}",rg,a,f"Area Manager {a}",t,b]
            for p in range(3):
                tg=int(base*random.uniform(.8,1.3)*(1,0.7,0.3)[p]*10)
                row+= [tg,int(tg*random.uniform(.55,1.25))]
            row.append(round(random.uniform(.6,1.2),3))  # last RPM achievement
            stores.append(row);i+=1
wb=Workbook()
hdr=PatternFill("solid",fgColor="1F3A5F");hf=Font(bold=True,color="FFFFFF");thin=Side(style="thin",color="D0D7DE")
def head(ws,r,cols):
    ws.row_dimensions[r].height=32
    for c,v in enumerate(cols,1):
        x=ws.cell(r,c,v);x.fill=hdr;x.font=hf;x.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True)
# Home
h=wb.active;h.title="Home"
h["A1"]="Retail Performance Summary (RPM-style) - SAMPLE DATA";h["A1"].font=Font(size=16,bold=True)
h["A3"]="Date of RPM";h["B3"]=datetime.date(2026,11,24);h["B3"].number_format="dd-mmm-yyyy"
h["A4"]="Excellence threshold (Vs >=)";h["B4"]=1.0;h["B4"].number_format="0%"
h["A5"]="Alert threshold (Vs <)";h["B5"]=0.8;h["B5"].number_format="0%"
h["A7"]="All data is randomly generated for a fictional retail chain. Stores, areas and managers are placeholders."
h["A8"]="Edit blue cells; every other sheet recalculates."
h["B3"].font=h["B4"].font=h["B5"].font=Font(color="0000FF",bold=True)
h.column_dimensions["A"].width=32;h.column_dimensions["B"].width=16
# Data
d=wb.create_sheet("Data")
cols=["Store ID","Store","Region","Area","Area Manager","Type","Band","Voice Target","Voice Actual","Data Target","Data Actual","Devices Target","Devices Actual","Last RPM Vs"]
head(d,1,cols)
for r,row in enumerate(stores,2):
    for c,v in enumerate(row,1): d.cell(r,c,v)
    for c in (8,9,10,11,12,13): d.cell(r,c).font=Font(color="0000FF")
    d.cell(r,14).number_format="0%"
n=len(stores)+1
for c,w in zip("ABCDEFGHIJKLMN",[10,12,9,7,18,10,6,10,10,10,10,11,11,11]): d.column_dimensions[c].width=w
d.freeze_panes="A2"
# Store
s=wb.create_sheet("Store")
s["A1"]='="Stores Performance "&TEXT(Home!B3,"dd-mmm-yyyy")';s["A1"].font=Font(size=14,bold=True)
head(s,3,["Store ID","Store","Region","Area","Type","Band","Target (all)","Actual (all)","Vs % (all)","Voice Vs","Data Vs","Devices Vs","Last RPM Vs","Change","Rank","Status"])
for r in range(2,n+1):
    o=r+2
    s[f"A{o}"]=f"=Data!A{r}";s[f"B{o}"]=f"=Data!B{r}";s[f"C{o}"]=f"=Data!C{r}";s[f"D{o}"]=f"=Data!D{r}";s[f"E{o}"]=f"=Data!F{r}";s[f"F{o}"]=f"=Data!G{r}"
    s[f"G{o}"]=f"=Data!H{r}+Data!J{r}+Data!L{r}";s[f"H{o}"]=f"=Data!I{r}+Data!K{r}+Data!M{r}"
    s[f"I{o}"]=f'=IFERROR(H{o}/G{o},"")'
    s[f"J{o}"]=f'=IFERROR(Data!I{r}/Data!H{r},"")';s[f"K{o}"]=f'=IFERROR(Data!K{r}/Data!J{r},"")';s[f"L{o}"]=f'=IFERROR(Data!M{r}/Data!L{r},"")'
    s[f"M{o}"]=f"=Data!N{r}";s[f"N{o}"]=f'=IFERROR(I{o}-M{o},"")'
    s[f"O{o}"]=f'=IFERROR(RANK(I{o},$I$4:$I${n+2}),"")'
    s[f"P{o}"]=f'=IF(I{o}>=Home!$B$4,"Excellent",IF(I{o}<Home!$B$5,"Alert","On track"))'
    for c in "IJKLMN": s[f"{c}{o}"].number_format="0.0%"
last=n+2
s.conditional_formatting.add(f"I4:I{last}",DataBarRule(start_type="num",start_value=0,end_type="num",end_value=1.5,color="5B9BD5"))
s.conditional_formatting.add(f"P4:P{last}",CellIsRule(operator="equal",formula=['"Alert"'],font=Font(color="C00000",bold=True)))
s.conditional_formatting.add(f"P4:P{last}",CellIsRule(operator="equal",formula=['"Excellent"'],font=Font(color="007A33",bold=True)))
for c,w in zip("ABCDEFGHIJKLMNOP",[10,12,9,7,10,6,11,11,10,9,9,9,11,9,7,11]): s.column_dimensions[c].width=w
s.freeze_panes="C4"
# Region_Area
ra=wb.create_sheet("Region_Area")
ra["A1"]='="Performance by Region & Area "&TEXT(Home!B3,"dd-mmm-yyyy")';ra["A1"].font=Font(size=14,bold=True)
head(ra,3,["Region","Area","Stores","Target","Actual","Vs %","Last RPM Vs (avg)","Change","Share of total actual"])
rows=[(rg,a) for rg,aa in regions.items() for a in aa]
for k,(rg,a) in enumerate(rows):
    o=4+k
    ra[f"A{o}"]=rg;ra[f"B{o}"]=a
    ra[f"C{o}"]=f"=COUNTIF(Store!$D$4:$D${last},B{o})"
    ra[f"D{o}"]=f"=SUMIF(Store!$D$4:$D${last},B{o},Store!$G$4:$G${last})"
    ra[f"E{o}"]=f"=SUMIF(Store!$D$4:$D${last},B{o},Store!$H$4:$H${last})"
    ra[f"F{o}"]=f'=IFERROR(E{o}/D{o},"")'
    ra[f"G{o}"]=f'=IFERROR(AVERAGEIF(Store!$D$4:$D${last},B{o},Store!$M$4:$M${last}),"")'
    ra[f"H{o}"]=f'=IFERROR(F{o}-G{o},"")'
    ra[f"I{o}"]=f"=E{o}/$E${4+len(rows)}"
    for c in "FGHI": ra[f"{c}{o}"].number_format="0.0%"
t=4+len(rows)
ra[f"A{t}"]="Total";ra[f"A{t}"].font=Font(bold=True)
for c in "CDE": ra[f"{c}{t}"]=f"=SUM({c}4:{c}{t-1})";ra[f"{c}{t}"].font=Font(bold=True)
ra[f"F{t}"]=f"=E{t}/D{t}";ra[f"F{t}"].number_format="0.0%";ra[f"F{t}"].font=Font(bold=True)
for c,w in zip("ABCDEFGHI",[10,8,8,10,10,9,14,9,16]): ra.column_dimensions[c].width=w
ch=BarChart();ch.type="col";ch.title="Vs % by area";ch.y_axis.number_format="0%";ch.height=8;ch.width=18
ch.add_data(Reference(ra,min_col=6,min_row=3,max_row=t-1),titles_from_data=True);ch.set_categories(Reference(ra,min_col=2,min_row=4,max_row=t-1));ch.legend=None
ra.add_chart(ch,"K3")
# Top_Least
tl=wb.create_sheet("Top_Least")
tl["A1"]='="Top & lowest stores "&TEXT(Home!B3,"dd-mmm-yyyy")';tl["A1"].font=Font(size=14,bold=True)
tl["A2"]=f'=COUNTIF(Store!I4:I{last},">="&Home!B4)&" stores at or above "&TEXT(Home!B4,"0%")&" | "&COUNTIF(Store!I4:I{last},"<"&Home!B5)&" stores below "&TEXT(Home!B5,"0%")'
head(tl,4,["Rank","Store","Area","Vs %","Change vs last","","Rank (least)","Store","Area","Vs %","Change vs last"])
N=10
for k in range(N):
    o=5+k
    tl[f"A{o}"]=k+1;tl[f"G{o}"]=k+1
    for (rc,cols_) in (("A",("B","C","D","E")),("G",("H","I","J","K"))):
        fn="LARGE" if rc=="A" else "SMALL"
        # helper: value, then match on value (ties unlikely with random floats)
        val=f"{fn}(Store!$I$4:$I${last},{rc}{o})"
        m=f"MATCH({val},Store!$I$4:$I${last},0)"
        tl[f"{cols_[0]}{o}"]=f"=INDEX(Store!$B$4:$B${last},{m})"
        tl[f"{cols_[1]}{o}"]=f"=INDEX(Store!$D$4:$D${last},{m})"
        tl[f"{cols_[2]}{o}"]=f"={val}"
        tl[f"{cols_[3]}{o}"]=f"=INDEX(Store!$N$4:$N${last},{m})"
        tl[f"{cols_[2]}{o}"].number_format="0.0%";tl[f"{cols_[3]}{o}"].number_format="+0.0%;-0.0%"
for c,w in zip("ABCDEFGHIJK",[7,12,8,9,14,3,11,12,8,9,14]): tl.column_dimensions[c].width=w
for w in wb:
    w.page_setup.orientation="landscape";w.page_setup.fitToWidth=1;w.page_setup.fitToHeight=0;w.sheet_properties.pageSetUpPr=__import__("openpyxl").worksheet.properties.PageSetupProperties(fitToPage=True)
wb.save("RPM_Style_Performance_Summary_SAMPLE.xlsx")
print(len(stores),"stores")
