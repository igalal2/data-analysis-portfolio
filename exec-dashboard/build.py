import json, random
random.seed(42)
months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
cats=[("Facilities & Maintenance","صيانة المرافق"),("Office Supplies","مستلزمات مكتبية"),("Transport & Fleet","النقل والأسطول"),("Utilities","المرافق العامة"),("Security Services","خدمات الأمن"),("IT & Telecom","تقنية واتصالات")]
budget=[random.randint(420,900)*1000 for _ in cats]
actual=[int(b*random.uniform(.62,1.08)) for b in budget]
monthly=[[int(a/12*random.uniform(.6,1.4)) for _ in months] for a in actual]
suppliers=[f"Supplier {chr(65+i)}" for i in range(10)]
sup=sorted([random.randint(80,600)*1000 for _ in suppliers],reverse=True)
match={"Matched":int(random.uniform(78,86)),"Price variance":8,"Qty variance":5}
match["Missing receipt"]=100-sum(match.values())
grni=[("0-30 days",420),("31-60",260),("61-90",130),("90+",55)]
stock=[]
for i in range(1,31):
    on=random.randint(0,400); rp=random.randint(40,150)
    stock.append({"sku":f"SKU-{1000+i}","item":random.choice(["Paper A4","Toner","Cleaning kit","Filters","Batteries","Cables","Gloves","Bottled water"])+f" #{i}","on_hand":on,"reorder":rp,"unit":random.randint(3,90)})
data={"cats":cats,"budget":budget,"actual":actual,"monthly":monthly,"months":months,"suppliers":suppliers,"sup":sup,"match":match,"grni":grni,"stock":stock}
tpl=open("template.html",encoding="utf-8").read()
chart=open("chart.umd.js",encoding="utf-8").read()
out=tpl.replace("/*DATA*/",json.dumps(data,ensure_ascii=False)).replace("/*CHART*/",chart)
open("Executive_Dashboard_Sample.html","w",encoding="utf-8").write(out)
