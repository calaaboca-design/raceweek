import json, datetime as dt
from zoneinfo import ZoneInfo
D=dt.date.fromisoformat
def at(day, hm, tz, shift=0):
    h,m=map(int,hm.split(':'))
    t=dt.datetime.combine(day+dt.timedelta(days=shift), dt.time(h,m), ZoneInfo(tz))
    return t.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
def plus(hm, mins):
    h,m=map(int,hm.split(':')); t=h*60+m+mins; return f"{t//60:02d}:{t%60:02d}"
ev=[]
# F1: name, circuit, city, country code, tz, race date, race local time, sprint
f1=[("Bahrain GP","Bahrain International Circuit","Sakhir","BH","Asia/Bahrain","2027-03-14","18:00",1),
("Saudi Arabian GP","Jeddah Corniche Circuit","Jeddah","SA","Asia/Riyadh","2027-03-21","20:00",0),
("Australian GP","Albert Park","Melbourne","AU","Australia/Melbourne","2027-04-04","15:00",1),
("Japanese GP","Suzuka","Suzuka","JP","Asia/Tokyo","2027-04-11","14:00",1),
("Chinese GP","Shanghai International Circuit","Shanghai","CN","Asia/Shanghai","2027-04-18","15:00",0),
("Miami GP","Miami International Autodrome","Miami","US","America/New_York","2027-05-02","16:00",0),
("Canadian GP","Circuit Gilles Villeneuve","Montreal","CA","America/Toronto","2027-05-23","14:00",1),
("Monaco GP","Circuit de Monaco","Monte Carlo","MC","Europe/Monaco","2027-06-06","15:00",1),
("Portuguese GP","Algarve International Circuit","Portimão","PT","Europe/Lisbon","2027-06-20","15:00",0),
("British GP","Silverstone","Silverstone","GB","Europe/London","2027-07-04","15:00",1),
("Austrian GP","Red Bull Ring","Spielberg","AT","Europe/Vienna","2027-07-11","15:00",0),
("Belgian GP","Spa-Francorchamps","Stavelot","BE","Europe/Brussels","2027-07-25","15:00",0),
("Hungarian GP","Hungaroring","Budapest","HU","Europe/Budapest","2027-08-01","15:00",0),
("Italian GP","Monza","Monza","IT","Europe/Rome","2027-09-05","15:00",1),
("Spanish GP","Madring","Madrid","ES","Europe/Madrid","2027-09-12","15:00",0),
("Azerbaijan GP","Baku City Circuit","Baku","AZ","Asia/Baku","2027-09-26","15:00",0),
("Turkish GP","Istanbul Park","Istanbul","TR","Europe/Istanbul","2027-10-03","15:00",0),
("Singapore GP","Marina Bay","Singapore","SG","Asia/Singapore","2027-10-10","20:00",0),
("United States GP","Circuit of the Americas","Austin","US","America/Chicago","2027-10-24","14:00",0),
("Mexico City GP","Autódromo Hermanos Rodríguez","Mexico City","MX","America/Mexico_City","2027-10-31","14:00",0),
("São Paulo GP","Interlagos","São Paulo","BR","America/Sao_Paulo","2027-11-07","14:00",1),
("Las Vegas GP","Las Vegas Strip Circuit","Las Vegas","US","America/Los_Angeles","2027-11-20","20:00",0),
("Qatar GP","Lusail International Circuit","Lusail","QA","Asia/Qatar","2027-12-05","19:00",1),
("Abu Dhabi GP","Yas Marina","Abu Dhabi","AE","Asia/Dubai","2027-12-12","17:00",1)]
for i,(n,c,city,cc,tz,d,rt,sp) in enumerate(f1,1):
    d=D(d); s=-1 if n=="Las Vegas GP" else 0  # Vegas race on Saturday: everything a day earlier
    if sp: ss=[("fp1",plus(rt,-150),-2),("sq",plus(rt,90),-2),("sprint",plus(rt,-180),-1),("quali",plus(rt,60),-1),("race",rt,0)]
    else:  ss=[("fp1",plus(rt,-90),-2),("fp2",plus(rt,120),-2),("fp3",plus(rt,-150),-1),("quali",plus(rt,60),-1),("race",rt,0)]
    if n=="Las Vegas GP": ss=[("fp1","18:30",-2),("fp2","22:00",-2),("fp3","18:30",-1),("quali","22:00",-1),("race","20:00",0)]
    ev.append(dict(s="f1",r=i,n=n,c=c,city=city,cc=cc,sp=sp,ss=[[k,at(d,t,tz,o)] for k,t,o in ss]))
mg=[("Thailand GP","Chang International Circuit","Buriram","TH","Asia/Bangkok","2027-03-07","15:00"),
("Qatar GP","Lusail International Circuit","Lusail","QA","Asia/Qatar","2027-03-14","19:00"),
("Brazil GP","Autódromo de Goiânia","Goiânia","BR","America/Sao_Paulo","2027-04-04","14:00"),
("Argentina GP","Autódromo Oscar y Juan Gálvez","Buenos Aires","AR","America/Argentina/Buenos_Aires","2027-04-11","14:00"),
("Americas GP","Circuit of the Americas","Austin","US","America/Chicago","2027-04-25","13:00"),
("Spanish GP","Circuito de Jerez","Jerez","ES","Europe/Madrid","2027-05-09","14:00"),
("French GP","Bugatti Circuit","Le Mans","FR","Europe/Paris","2027-05-16","14:00"),
("Italian GP","Mugello","Scarperia","IT","Europe/Rome","2027-05-30","14:00"),
("Catalan GP","Circuit de Barcelona-Catalunya","Barcelona","ES","Europe/Madrid","2027-06-13","14:00"),
("Dutch TT","TT Circuit Assen","Assen","NL","Europe/Amsterdam","2027-06-27","14:00"),
("German GP","Sachsenring","Hohenstein-Ernstthal","DE","Europe/Berlin","2027-07-11","14:00"),
("Czech GP","Automotodrom Brno","Brno","CZ","Europe/Prague","2027-07-18","14:00"),
("British GP","Silverstone","Silverstone","GB","Europe/London","2027-08-15","13:00"),
("Austrian GP","Red Bull Ring","Spielberg","AT","Europe/Vienna","2027-08-29","14:00"),
("San Marino GP","Misano World Circuit","Misano","IT","Europe/Rome","2027-09-12","14:00"),
("Aragon GP","MotorLand Aragón","Alcañiz","ES","Europe/Madrid","2027-09-19","14:00"),
("Portuguese GP","Algarve International Circuit","Portimão","PT","Europe/Lisbon","2027-10-03","14:00"),
("Japanese GP","Mobility Resort Motegi","Motegi","JP","Asia/Tokyo","2027-10-17","14:00"),
("Malaysian GP","Sepang International Circuit","Sepang","MY","Asia/Kuala_Lumpur","2027-10-24","15:00"),
("Indonesian GP","Mandalika Circuit","Lombok","ID","Asia/Makassar","2027-10-31","15:00"),
("Australian GP","Adelaide Street Circuit","Adelaide","AU","Australia/Adelaide","2027-11-14","14:00"),
("Valencia GP","Circuit Ricardo Tormo","Cheste","ES","Europe/Madrid","2027-11-28","14:00")]
for i,(n,c,city,cc,tz,d,rt) in enumerate(mg,1):
    d=D(d)
    ss=[("fp1",plus(rt,-195),-2),("prac",plus(rt,60),-2),("quali",plus(rt,-190),-1),("sprint",plus(rt,60),-1),("race",rt,0)]
    ev.append(dict(s="motogp",r=i,n=n,c=c,city=city,cc=cc,sp=1,ss=[[k,at(d,t,tz,o)] for k,t,o in ss]))
# WEC: name, circuit, city, cc, tz, race start date, start time, length label
we=[("Qatar 1812 km","Lusail International Circuit","Lusail","QA","Asia/Qatar","2027-03-27","13:00","1812 km"),
("6 Hours of Imola","Autodromo Enzo e Dino Ferrari","Imola","IT","Europe/Rome","2027-04-11","13:00","6h"),
("6 Hours of Silverstone","Silverstone","Silverstone","GB","Europe/London","2027-04-25","12:00","6h"),
("6 Hours of Spa-Francorchamps","Spa-Francorchamps","Stavelot","BE","Europe/Brussels","2027-05-15","13:00","6h"),
("24 Hours of Le Mans","Circuit de la Sarthe","Le Mans","FR","Europe/Paris","2027-06-12","16:00","24h"),
("6 Hours of São Paulo","Interlagos","São Paulo","BR","America/Sao_Paulo","2027-07-11","11:30","6h"),
("Lone Star Le Mans","Circuit of the Americas","Austin","US","America/Chicago","2027-09-11","12:30","6h"),
("6 Hours of Fuji","Fuji Speedway","Oyama","JP","Asia/Tokyo","2027-09-26","11:00","6h"),
("8 Hours of Bahrain","Bahrain International Circuit","Sakhir","BH","Asia/Bahrain","2027-11-06","14:00","8h")]
for i,(n,c,city,cc,tz,d,rt,l) in enumerate(we,1):
    d=D(d); qo=-3 if "Le Mans" in n and "24" in n else -1
    ss=[("hyper","15:00" if qo==-1 else "20:00",qo),("race",rt,0)]
    ev.append(dict(s="wec",r=i,n=n,c=c,city=city,cc=cc,len=l,ss=[[k,at(d,t,tz,o)] for k,t,o in ss]))
ev.sort(key=lambda e:e["ss"][-1][1])

# ---------- more series (added 2026-12-15) ----------
import sys
def add(s,r,n,c,city,cc,tz,ss,**kw):
    ev.append(dict(s=s,r=r,n=n,c=c,city=city,cc=cc,ss=[[k,at(D(d),t,tz)] for k,d,t in ss],**kw))
ET,CT,MT,PT="America/New_York","America/Chicago","America/Phoenix","America/Los_Angeles"
# Formula E 2026/27: qualifying + race same day
fe=[("Mexico City E-Prix","Autódromo Hermanos Rodríguez","Mexico City","MX","America/Mexico_City",["2027-01-16"],"16:05"),
("Austin E-Prix","Circuit of the Americas","Austin","US",CT,["2027-02-06"],"15:05"),
("Miami E-Prix","Miami International Autodrome","Miami","US",ET,["2027-02-20"],"15:05"),
("São Paulo E-Prix","Anhembi Sambadrome Circuit","São Paulo","BR","America/Sao_Paulo",["2027-03-13"],"14:05"),
("Sanya E-Prix","Haitang Bay Circuit","Sanya","CN","Asia/Shanghai",["2027-04-03"],"15:05"),
# Jeddah moved from 18-19 Dec 2026 to 16-17 Apr 2027 (Formula E, 12 Nov 2026); Sanya moved to 3 Apr
("Jeddah E-Prix","Jeddah Corniche Circuit","Jeddah","SA","Asia/Riyadh",["2027-04-16","2027-04-17"],"20:00"),
("Monaco E-Prix","Circuit de Monaco","Monte Carlo","MC","Europe/Monaco",["2027-05-01","2027-05-02"],"15:05"),
("Berlin E-Prix","Tempelhof Airport Street Circuit","Berlin","DE","Europe/Berlin",["2027-05-08","2027-05-09"],"15:05"),
("London E-Prix","Brands Hatch","Kent","GB","Europe/London",["2027-05-29","2027-05-30"],"15:05"),
("Zandvoort E-Prix","Circuit Zandvoort","Zandvoort","NL","Europe/Amsterdam",["2027-06-18","2027-06-19"],"15:05"),
("Madrid E-Prix","Circuito del Jarama","Madrid","ES","Europe/Madrid",["2027-06-26","2027-06-27"],"15:05"),
("Shanghai E-Prix","Shanghai International Circuit","Shanghai","CN","Asia/Shanghai",["2027-07-10","2027-07-11"],"15:05"),
("Tokyo E-Prix","Tokyo Street Circuit","Tokyo","JP","Asia/Tokyo",["2027-07-24","2027-07-25"],"15:05")]
rnd=1
for n,c,city,cc,tz,days,rt in fe:
    ss=[]
    for i,d in enumerate(days):
        sfx="" if len(days)==1 else str(i+1)
        ss+= [("quali"+sfx,d,plus(rt,-275)),("race"+sfx,d,rt)]
    add("fe",rnd,n,c,city,cc,tz,ss,dh=len(days)>1); rnd+=len(days)
# IndyCar 2027 (qualifying day before, race last day; times estimated from the FOX broadcast start times of 15 Dec 2026)
ic=[("Grand Prix of St. Petersburg","Streets of St. Petersburg","St. Petersburg","US",ET,"2027-03-07","12:00"),
("Phoenix","Phoenix Raceway","Avondale","US",MT,"2027-03-13","19:00"),
("Grand Prix of Arlington","Streets of Arlington","Arlington","US",CT,"2027-03-21","12:00"),
("Grand Prix of Alabama","Barber Motorsports Park","Birmingham","US",CT,"2027-04-04","12:00"),
("Grand Prix of Long Beach","Streets of Long Beach","Long Beach","US",PT,"2027-04-18","14:30"),
("Kansas","Kansas Speedway","Kansas City","US",CT,"2027-05-08","14:00"),
("Sonsio Grand Prix","Indianapolis Motor Speedway","Indianapolis","US",ET,"2027-05-15","14:00"),
("Indianapolis 500","Indianapolis Motor Speedway (oval)","Indianapolis","US",ET,"2027-05-30","12:45"),
("Detroit Grand Prix","Streets of Detroit","Detroit","US",ET,"2027-06-06","12:00"),
("World Wide Technology Raceway","World Wide Technology Raceway","Madison","US",CT,"2027-06-13","19:00"),
("Road America","Road America","Elkhart Lake","US",CT,"2027-06-27","13:00"),
("Mid-Ohio","Mid-Ohio Sports Car Course","Lexington","US",ET,"2027-07-04","12:00"),
("Barcelona","Circuit de Barcelona-Catalunya","Barcelona","ES","Europe/Madrid","2027-07-18","18:00"),
("Grand Prix of Portland","Portland International Raceway","Portland","US",PT,"2027-08-01","12:00"),
("Ontario Honda Dealers Indy Toronto","Markham Street Circuit","Markham","CA","America/Toronto","2027-08-15","12:00"),
("Milwaukee Mile Race 1","Milwaukee Mile","West Allis","US",CT,"2027-08-28","15:00"),
("Milwaukee Mile Race 2","Milwaukee Mile","West Allis","US",CT,"2027-08-29","12:00"),
("Monterey Grand Prix","WeatherTech Raceway Laguna Seca","Monterey","US",PT,"2027-09-05","12:00")]
for i,(n,c,city,cc,tz,d,t) in enumerate(ic,1):
    q=[] if "500" in n or "Race 2" in n else [("quali",str(D(d)-dt.timedelta(days=1)),"14:30")]
    add("indycar",i,n,c,city,cc,tz,q+[("race",d,t)],cl=1 if "500" in n else 0)
# NASCAR Cup 2027 (race only; Saturday = night race)
TR={"Daytona":("Daytona International Speedway","Daytona Beach",ET),"Atlanta":("EchoPark Speedway","Hampton",ET),"Austin":("Circuit of the Americas","Austin",CT),
"Phoenix":("Phoenix Raceway","Avondale",MT),"Las Vegas":("Las Vegas Motor Speedway","Las Vegas",PT),"Darlington":("Darlington Raceway","Darlington",ET),
"Bristol":("Bristol Motor Speedway","Bristol",ET),"Martinsville":("Martinsville Speedway","Ridgeway",ET),"Talladega":("Talladega Superspeedway","Lincoln",CT),
"Texas":("Texas Motor Speedway","Fort Worth",CT),"Kansas":("Kansas Speedway","Kansas City",CT),"Dover":("Dover Motor Speedway","Dover",ET),
"North Wilkesboro":("North Wilkesboro Speedway","North Wilkesboro",ET),"Charlotte":("Charlotte Motor Speedway","Concord",ET),"Nashville":("Nashville Superspeedway","Lebanon",CT),
"Pocono":("Pocono Raceway","Long Pond",ET),"Michigan":("Michigan International Speedway","Brooklyn",ET),"Chicagoland":("Chicagoland Speedway","Joliet",CT),
"Iowa":("Iowa Speedway","Newton",CT),"Sonoma":("Sonoma Raceway","Sonoma",PT),"Indianapolis":("Indianapolis Motor Speedway (oval)","Indianapolis",ET),
"Naval Base Coronado":("Naval Base Coronado Street Course","San Diego",PT),"St. Louis":("World Wide Technology Raceway","Madison",CT),
"Richmond":("Richmond Raceway","Richmond",ET),"Watkins Glen":("Watkins Glen International","Watkins Glen",ET),"New Hampshire":("New Hampshire Motor Speedway","Loudon",ET),
"Homestead":("Homestead-Miami Speedway","Homestead",ET)}
nc=[("Feb 13","Daytona","The Clash"),("Feb 21","Daytona","Daytona 500"),("Feb 28","Atlanta",""),("Mar 7","Austin",""),("Mar 14","Phoenix",""),("Mar 21","Las Vegas",""),
("Apr 4","Darlington",""),("Apr 11","Bristol",""),("Apr 18","Martinsville",""),("Apr 25","Talladega",""),("May 2","Texas",""),("May 9","Kansas",""),("May 16","Dover",""),
("May 23","North Wilkesboro","All-Star Race"),("May 30","Charlotte","Coca-Cola 600"),("Jun 6","Nashville",""),("Jun 13","Pocono",""),("Jun 20","Michigan",""),("Jun 27","Chicagoland",""),
("Jul 4","Iowa",""),("Jul 11","Sonoma",""),("Jul 18","Atlanta",""),("Jul 25","Indianapolis","Brickyard 400"),("Aug 1","Naval Base Coronado",""),("Aug 14","Bristol","Bristol Night Race"),
("Aug 22","St. Louis",""),("Aug 28","Daytona",""),("Sep 5","Darlington","Southern 500"),("Sep 11","Richmond",""),("Sep 19","Watkins Glen",""),("Sep 26","New Hampshire",""),
("Oct 3","Kansas",""),("Oct 10","Las Vegas",""),("Oct 17","Charlotte",""),("Oct 24","Phoenix",""),("Oct 31","Talladega",""),("Nov 7","Martinsville",""),("Nov 14","Homestead","")]
r=0
for ds,tk,nm in nc:
    d=dt.datetime.strptime(ds+" 2027","%b %d %Y").date(); c,city,tz=TR[tk]
    t="20:00" if d.weekday()==5 else ("14:30" if nm=="Daytona 500" else ("18:00" if nm=="Coca-Cola 600" else ("20:00" if nm=="All-Star Race" else "15:00")))
    ex=nm in("The Clash","All-Star Race")
    if not ex: r+=1
    add("nascar",0 if ex else r,nm or tk,c,city,"US",tz,[("race",str(d),t)],cl=1 if nm=="Daytona 500" else 0)
# IMSA WeatherTech 2027 (race start, estimated)
im=[("Rolex 24 At Daytona","Daytona International Speedway","Daytona Beach","US",ET,"2027-01-30","13:40","24h",1),
("Twelve Hours of Sebring","Sebring International Raceway","Sebring","US",ET,"2027-03-20","10:10","12h",1),
("Grand Prix of Long Beach","Streets of Long Beach","Long Beach","US",PT,"2027-04-17","16:05","100 min",0),
("Monterey SportsCar Championship","WeatherTech Raceway Laguna Seca","Monterey","US",PT,"2027-05-02","13:05","2h40",0),
("Detroit Grand Prix","Streets of Detroit","Detroit","US",ET,"2027-06-05","15:00","100 min",0),
("Six Hours of The Glen","Watkins Glen International","Watkins Glen","US",ET,"2027-06-27","10:40","6h",0),
("Canadian Tire Motorsport Park","Canadian Tire Motorsport Park","Bowmanville","CA","America/Toronto","2027-07-11","14:05","2h40",0),
("Road America","Road America","Elkhart Lake","US",CT,"2027-08-01","11:10","6h",0),
("VIR","Virginia International Raceway","Alton","US",ET,"2027-08-22","13:05","2h40",0),
("Battle on the Bricks","Indianapolis Motor Speedway","Indianapolis","US",ET,"2027-09-19","13:05","2h40",0),
("Petit Le Mans","Michelin Raceway Road Atlanta","Braselton","US",ET,"2027-10-09","12:10","10h",0)]
for i,(n,c,city,cc,tz,d,t,l,cl) in enumerate(im,1):
    add("imsa",i,n,c,city,cc,tz,[("race",d,t)],len=l,cl=cl)
# WRC 2027: start Thursday evening, Power Stage Sunday
wr=[("Rallye Monte-Carlo","Monte Carlo","MC","Europe/Monaco","2027-01-21",1),("Rally Sweden","Umeå","SE","Europe/Stockholm","2027-02-18",0),
("Safari Rally Kenya","Naivasha","KE","Africa/Nairobi","2027-03-18",0),("Croatia Rally","Rijeka","HR","Europe/Zagreb","2027-04-08",0),
("Rally Islas Canarias","Las Palmas","ES","Atlantic/Canary","2027-05-06",0),("Rally Japan","Toyota City","JP","Asia/Tokyo","2027-06-03",0),
("Acropolis Rally Greece","Lamia","GR","Europe/Athens","2027-06-24",0),("Rally d'Italia","Rome","IT","Europe/Rome","2027-07-08",0),
("Rally Estonia","Tartu","EE","Europe/Tallinn","2027-07-22",0),("Rally Finland","Jyväskylä","FI","Europe/Helsinki","2027-07-29",0),
("Rally USA","Knoxville","US",ET,"2027-08-26",0),("Rally Scotland","Scotland","GB","Europe/London","2027-09-30",0),
("Rally del Paraguay","Encarnación","PY","America/Asuncion","2027-10-21",0),("Rally Chile Biobío","Concepción","CL","America/Santiago","2027-11-04",0),
("Rally Saudi Arabia","Jeddah","SA","Asia/Riyadh","2027-11-25",0)]
for i,(n,city,cc,tz,d,cl) in enumerate(wr,1):
    d0=D(d); add("wrc",i,n,"Special stages around "+city,city,cc,tz,[("start",d,"19:00"),("power",str(d0+dt.timedelta(days=3)),"13:15")],cl=cl)
# Dakar 2027 (start base moved from Loulé/Faro to the Algarve circuit in Portimão, Nov 2026)
# the prologue and all 12 stages with official first-start times are in official.json ("dakar-1"), which replaces these estimates
add("dakar",1,"Dakar Rally","Portugal to Morocco","Portimão → Marrakech","PT","Europe/Lisbon",[("prologue","2027-01-09","10:00"),("stage1","2027-01-10","08:00")],cl=1)
ev[-1]["ss"].append(["finish",at(D("2027-01-23"),"10:00","Africa/Casablanca")])
# WorldSBK 2027 (provisional)
sb=[("Australian Round","Phillip Island Grand Prix Circuit","Phillip Island","AU","Australia/Melbourne","2027-02-21"),
("Portuguese Round","Algarve International Circuit","Portimão","PT","Europe/Lisbon","2027-03-21"),
("Spanish Round","Circuit Ricardo Tormo","Cheste","ES","Europe/Madrid","2027-04-04"),
("Dutch Round","TT Circuit Assen","Assen","NL","Europe/Amsterdam","2027-04-18"),
("Aragon Round","MotorLand Aragón","Alcañiz","ES","Europe/Madrid","2027-05-23"),
("Czech Round","Autodrom Most","Most","CZ","Europe/Prague","2027-06-06"),
("Emilia-Romagna Round","Misano World Circuit","Misano","IT","Europe/Rome","2027-06-20"),
("UK Round","Donington Park","Castle Donington","GB","Europe/London","2027-07-11"),
("French Round","Circuit de Nevers Magny-Cours","Magny-Cours","FR","Europe/Paris","2027-09-05"),
("Italian Round","Cremona Circuit","Cremona","IT","Europe/Rome","2027-09-26"),
("Estoril Round","Autódromo do Estoril","Estoril","PT","Europe/Lisbon","2027-10-17"),
("Chinese Round","Shanghai International Circuit","Shanghai","CN","Asia/Shanghai","2027-10-31")]
for i,(n,c,city,cc,tz,d) in enumerate(sb,1):
    d0=D(d); sat=str(d0-dt.timedelta(days=1))
    add("wsbk",i,n,c,city,cc,tz,[("superpole",sat,"11:00"),("race1",sat,"14:00"),("spr",d,"11:00"),("race2",d,"14:00")])
# Supercars 2027 (main race on the final day)
sc=[("Sydney Super440","Sydney Motorsport Park","Sydney","Australia/Sydney","2027-02-28"),("Tasmania Super440","Symmons Plains Raceway","Launceston","Australia/Hobart","2027-03-14"),
("Melbourne SuperSprint","Albert Park","Melbourne","Australia/Melbourne","2027-04-04"),("Christchurch Super440","Ruapuna Raceway","Christchurch","Pacific/Auckland","2027-05-09"),
("Taupō Super440","Taupō International Motorsport Park","Taupō","Pacific/Auckland","2027-05-16"),("Darwin Triple Crown","Hidden Valley Raceway","Darwin","Australia/Darwin","2027-06-20"),
("Townsville 500","Reid Park Street Circuit","Townsville","Australia/Brisbane","2027-07-11"),("Perth Super440","Wanneroo Raceway","Perth","Australia/Perth","2027-08-08"),
("Sandown 500","Sandown Raceway","Melbourne","Australia/Melbourne","2027-08-29"),("The Bend 500","The Bend Motorsport Park","Tailem Bend","Australia/Adelaide","2027-09-19"),
("Bathurst 1000","Mount Panorama Circuit","Bathurst","Australia/Sydney","2027-10-10"),("Gold Coast 500","Surfers Paradise Street Circuit","Gold Coast","Australia/Brisbane","2027-10-24"),
("Phillip Island 500","Phillip Island Grand Prix Circuit","Phillip Island","Australia/Melbourne","2027-11-07"),("Adelaide Grand Final","Adelaide Street Circuit","Adelaide","Australia/Adelaide","2027-11-28")]
for i,(n,c,city,tz,d) in enumerate(sc,1):
    cc="NZ" if "Auckland" in tz else "AU"; b="Bathurst" in n
    add("supercars",i,n,c,city,cc,tz,[("race",d,"11:15" if b else "14:00")],cl=1 if b else 0)
# Classic one-off events
add("tt",1,"Isle of Man TT","Snaefell Mountain Course","Douglas","IM","Europe/Isle_of_Man",[
 ("=Superbike TT","2027-06-05","13:00"),("=Supersport TT 1","2027-06-06","13:00"),("=Superstock TT","2027-06-08","10:45"),("=Sidecar TT 1","2027-06-08","14:00"),
 ("=Supersport TT 2","2027-06-09","10:45"),("=Sportbike TT 1","2027-06-09","14:00"),("=Senior TT (100th)","2027-06-11","13:00"),("=Sidecar TT 2","2027-06-12","10:45"),("=Sportbike TT 2","2027-06-12","14:00")],cl=1)
add("n24",1,"Nürburgring 24 Hours","Nürburgring Nordschleife","Nürburg","DE","Europe/Berlin",[("race","2027-05-29","15:30")],len="24h",cl=1)
# F2 / F3 on F1 weekends (estimated times relative to the F1 race)
F1I={x[0]:x for x in f1}
def feeder(s,gps,sched):
    for i,g in enumerate(gps,1):
        n,c,city,cc,tz,d,rt,sp=F1I[g]; d=D(d); s0=-1 if g=="Las Vegas GP" else 0
        add(s,i,n.replace(" GP"," round"),c,city,cc,tz,[(k,str(d+dt.timedelta(days=o)),plus(rt,m)) for k,o,m in sched])
F2G=["Bahrain GP","Saudi Arabian GP","Australian GP","Canadian GP","Monaco GP","British GP","Austrian GP","Italian GP","Spanish GP","Azerbaijan GP","Turkish GP","Mexico City GP","Qatar GP","Abu Dhabi GP"]
feeder("f2",F2G,[("prac",-2,-245),("quali",-2,-30),("sprint",-1,-340),("feature",0,-270)])
feeder("f3",F2G[:9]+["Turkish GP"],[("prac",-2,-330),("quali",-2,-150),("sprint",-1,-420),("feature",0,-380)])
# Moto2 / Moto3 on MotoGP weekends
for s,sched in (("moto3",[("prac",-2,-300),("quali",-1,-70),("race",0,-180)]),("moto2",[("prac",-2,-250),("quali",-1,-25),("race",0,-105)])):
    for i,(n,c,city,cc,tz,d,rt) in enumerate(mg,1):
        d=D(d); add(s,i,n,c,city,cc,tz,[(k,str(d+dt.timedelta(days=o)),plus(rt,m)) for k,o,m in sched])
# Super GT 2027 (provisional)
sg=[("Okayama GT 300km","Okayama International Circuit","Mimasaka","2027-04-04","13:30"),("Fuji GT 3 Hours","Fuji Speedway","Oyama","2027-05-04","13:30"),
("Sepang GT","Sepang International Circuit","Sepang","2027-06-19","17:00"),("Suzuka GT 300km","Suzuka","Suzuka","2027-08-01","14:30"),
("Suzuka 1000km (special)","Suzuka","Suzuka","2027-09-05","11:00"),("Sugo GT 300km","Sportsland Sugo","Murata","2027-09-19","13:30"),
("Autopolis GT 300km","Autopolis","Hita","2027-10-17","13:30"),("Fuji GT 300km","Fuji Speedway","Oyama","2027-11-07","13:30"),("Motegi GT 300km","Mobility Resort Motegi","Motegi","2027-11-21","13:00")]
r=0
for n,c,city,d,t in sg:
    sp="special" in n
    if not sp: r+=1
    tz="Asia/Kuala_Lumpur" if city=="Sepang" else "Asia/Tokyo"; cc="MY" if city=="Sepang" else "JP"
    q=str(D(d)-dt.timedelta(days=1)) if not city=="Sepang" else d
    add("supergt",0 if sp else r,n,c,city,cc,tz,[("quali",q,"14:00" if city!="Sepang" else "11:00"),("race",d,t)])
# DTM 2027: two races per weekend
dtm=[("Red Bull Ring","Red Bull Ring","Spielberg","AT","Europe/Vienna","2027-04-25"),("Oschersleben","Motorsport Arena Oschersleben","Oschersleben","DE","Europe/Berlin","2027-05-09"),
("Lausitzring","DEKRA Lausitzring","Klettwitz","DE","Europe/Berlin","2027-06-20"),("Norisring","Norisring","Nuremberg","DE","Europe/Berlin","2027-07-04"),
("Zandvoort","Circuit Zandvoort","Zandvoort","NL","Europe/Amsterdam","2027-08-08"),("Nürburgring","Nürburgring","Nürburg","DE","Europe/Berlin","2027-08-22"),
("Sachsenring","Sachsenring","Hohenstein-Ernstthal","DE","Europe/Berlin","2027-09-26"),("Hockenheim","Hockenheimring","Hockenheim","DE","Europe/Berlin","2027-10-10")]
for i,(n,c,city,cc,tz,d) in enumerate(dtm,1):
    sat=str(D(d)-dt.timedelta(days=1))
    add("dtm",i,n,c,city,cc,tz,[("race1",sat,"13:30"),("race2",d,"13:30")])
# ---------- more series (added 2026-12-16) ----------
for i,(c,d1,d2) in enumerate([("Suzuka","2027-03-13","2027-03-14"),("Mobility Resort Motegi","2027-04-17","2027-04-18"),("Autopolis","2027-05-15","2027-05-16"),
  ("Sportsland Sugo","2027-06-26","2027-06-27"),("Fuji Speedway","2027-07-17","2027-07-18"),("Fuji Speedway","2027-10-09","2027-10-10"),("Suzuka","2027-11-27","2027-11-28")],1):
    city={"Suzuka":"Suzuka","Mobility Resort Motegi":"Motegi","Autopolis":"Hita","Sportsland Sugo":"Murata","Fuji Speedway":"Oyama"}[c]
    add("superformula",i,city+(" (final)" if i==7 else ""),c,city,"JP","Asia/Tokyo",[("quali",d1,"10:30"),("race",d2,"14:30")])
gt=[("Paul Ricard 1000km","Circuit Paul Ricard","Le Castellet","FR","Europe/Paris","2027-04-18","E"),("Brands Hatch","Brands Hatch","Kent","GB","Europe/London","2027-05-02","S"),
("Imola 3 Hours","Autodromo Enzo e Dino Ferrari","Imola","IT","Europe/Rome","2027-05-23","E"),("24 Hours of Spa","Spa-Francorchamps","Stavelot","BE","Europe/Brussels","2027-06-27","24"),
("Misano","Misano World Circuit","Misano","IT","Europe/Rome","2027-07-18","S"),("Magny-Cours","Circuit de Nevers Magny-Cours","Magny-Cours","FR","Europe/Paris","2027-08-01","S"),
("Nürburgring 3 Hours","Nürburgring","Nürburg","DE","Europe/Berlin","2027-08-29","E"),("Zandvoort","Circuit Zandvoort","Zandvoort","NL","Europe/Amsterdam","2027-09-19","S"),
("Hungaroring","Hungaroring","Budapest","HU","Europe/Budapest","2027-10-03","S"),("Barcelona 3 Hours","Circuit de Barcelona-Catalunya","Barcelona","ES","Europe/Madrid","2027-10-24","E")]
for i,(n,c,city,cc,tz,d,k) in enumerate(gt,1):
    sat=str(D(d)-dt.timedelta(days=1))
    if k=="S": ss=[("race1",sat,"15:00"),("race2",d,"14:00")]
    elif k=="24": ss=[("race",sat,"16:30")]
    else: ss=[("race",d,"14:30")]
    add("gtwc",i,n,c,city,cc,tz,ss,cl=1 if k=="24" else 0,**({"len":"24h"} if k=="24" else {}))
bt=[("Donington Park","2027-04-11"),("Brands Hatch Indy","2027-05-09"),("Snetterton","2027-05-30"),("Oulton Park","2027-06-13"),("Thruxton","2027-07-25"),
("Knockhill","2027-08-08"),("Croft","2027-08-15"),("Donington Park GP","2027-09-12"),("Silverstone","2027-09-26"),("Brands Hatch GP","2027-10-10")]
BC={"Donington Park":("Donington Park","Castle Donington"),"Brands Hatch Indy":("Brands Hatch","Kent"),"Snetterton":("Snetterton Circuit","Snetterton"),"Oulton Park":("Oulton Park","Little Budworth"),
"Thruxton":("Thruxton Circuit","Andover"),"Knockhill":("Knockhill Racing Circuit","Dunfermline"),"Croft":("Croft Circuit","Darlington"),"Donington Park GP":("Donington Park","Castle Donington"),
"Silverstone":("Silverstone","Silverstone"),"Brands Hatch GP":("Brands Hatch","Kent")}
for i,(n,d) in enumerate(bt,1):
    c,city=BC[n]; add("btcc",i,n,c,city,"GB","Europe/London",[("quali",str(D(d)-dt.timedelta(days=1)),"15:45"),("race1",d,"11:40"),("race2",d,"14:20"),("race3",d,"16:40")])
ma=[("Daytona 200","Daytona International Speedway","Daytona Beach",ET,"2027-03-13",1),("Road Atlanta","Michelin Raceway Road Atlanta","Braselton",ET,"2027-04-18",0),
("Road America","Road America","Elkhart Lake",CT,"2027-06-06",0),("Ridge","Ridge Motorsports Park","Shelton",PT,"2027-06-27",0),("Laguna Seca","WeatherTech Raceway Laguna Seca","Monterey",PT,"2027-07-11",0),
("Mid-Ohio","Mid-Ohio Sports Car Course","Lexington",ET,"2027-08-01",0),("VIR","Virginia International Raceway","Alton",ET,"2027-08-15",0),("New Jersey","New Jersey Motorsports Park","Millville",ET,"2027-09-12",0),
("Utah","Utah Motorsports Campus","Grantsville","America/Denver","2027-09-26",0),("Las Vegas","Las Vegas Motor Speedway","Las Vegas",PT,"2027-10-17",0)]
for i,(n,c,city,tz,d,one) in enumerate(ma,1):
    sat=str(D(d)-dt.timedelta(days=1))
    add("motoamerica",i,n,c,city,"US",tz,[("race",d,"13:00")] if one else [("race1",sat,"13:30"),("race2",d,"13:30")])
sx=[("2027-01-09","Anaheim","Angel Stadium",PT),("2027-01-16","San Diego","Snapdragon Stadium",PT),("2027-01-23","Anaheim","Angel Stadium",PT),("2027-01-30","San Antonio","Alamodome",CT),
("2027-02-06","Tampa","Raymond James Stadium",ET),("2027-02-13","Glendale","State Farm Stadium",MT),("2027-02-20","Detroit","Ford Field",ET),("2027-02-27","Arlington","AT&T Stadium",CT),
("2027-03-06","Daytona Beach","Daytona International Speedway",ET),("2027-03-13","Indianapolis","Lucas Oil Stadium",ET),("2027-03-20","Seattle","Lumen Field",PT),
("2027-04-03","Foxborough","Gillette Stadium",ET),("2027-04-10","Baltimore","M&T Bank Stadium",ET),("2027-04-17","East Rutherford","MetLife Stadium",ET),
("2027-04-24","Pittsburgh","Acrisure Stadium",ET),("2027-05-08","Denver","Empower Field at Mile High","America/Denver"),("2027-05-15","Salt Lake City","Rice-Eccles Stadium","America/Denver")]
for i,(d,city,c,tz) in enumerate(sx,1):
    add("supercross",i,city,c,city,"US",tz,[("=Night show",d,"19:00")],nomap=1)
mx=[("2027-02-28","Andalucia","Almonte","ES","Europe/Madrid"),("2027-03-14","Argentina","Bariloche","AR","America/Argentina/Buenos_Aires"),("2027-03-28","Italy","Montevarchi","IT","Europe/Rome"),
("2027-04-04","Sardegna","Riola Sardo","IT","Europe/Rome"),("2027-04-18","Extremadura","Mérida","ES","Europe/Madrid"),("2027-04-25","Trentino","Pietramurata","IT","Europe/Rome"),
("2027-05-02","China","Shanghai","CN","Asia/Shanghai"),("2027-05-23","Portugal","Águeda","PT","Europe/Lisbon"),("2027-05-30","France","St. Jean d'Angély","FR","Europe/Paris"),
("2027-06-13","Latvia","Ķegums","LV","Europe/Riga"),("2027-06-20","Germany","Teutschenthal","DE","Europe/Berlin"),("2027-06-27","Great Britain","Foxhill","GB","Europe/London"),
("2027-07-25","Czech Republic","Loket","CZ","Europe/Prague"),("2027-08-01","Flanders","Lommel","BE","Europe/Brussels"),("2027-08-15","Sweden","Uddevalla","SE","Europe/Stockholm"),
("2027-08-22","Netherlands","Arnhem","NL","Europe/Amsterdam"),("2027-09-05","Türkiye","Afyonkarahisar","TR","Europe/Istanbul"),("2027-09-12","Ziyang","Ziyang","CN","Asia/Shanghai"),
("2027-09-19","Australia","Darwin","AU","Australia/Darwin"),("2027-10-03","Switzerland","Payerne","CH","Europe/Zurich")]
for i,(d,n,city,cc,tz) in enumerate(mx,1):
    add("mxgp",i,"MXGP of "+n,"Motocross track, "+city,city,cc,tz,[("=MXGP race 1",d,"14:15"),("=MXGP race 2",d,"17:10")],nomap=1)
add("pikes",1,"Pikes Peak Hill Climb","Pikes Peak Highway","Colorado Springs","US","America/Denver",[("=Race day",  "2027-06-27","08:00")],cl=1,nomap=1)
add("goodwood",1,"Goodwood Festival of Speed","Goodwood hill","Chichester","GB","Europe/London",[("=Gates open","2027-07-15","08:00"),("=Sunday shootout","2027-07-18","15:00")],nomap=1)
# ---------- Brazilian series (added 2026-12-28) ----------
BRT="America/Sao_Paulo"
BRV={"Chapecó":("Autódromo Márcio Vaccaro","Chapecó",BRT),"Interlagos":("Interlagos","São Paulo",BRT),"Brasília":("Autódromo Internacional Nelson Piquet","Brasília",BRT),
"Goiânia":("Autódromo de Goiânia","Goiânia",BRT),"Cuiabá":("Autódromo Internacional de Mato Grosso","Cuiabá","America/Cuiaba"),"Velocitta":("Autódromo Velocitta","Mogi Guaçu",BRT),
"Cascavel":("Autódromo Zilmar Beux","Cascavel",BRT),"Santa Cruz do Sul":("Autódromo Internacional de Santa Cruz do Sul","Santa Cruz do Sul",BRT),
"Curvelo":("Circuito dos Cristais","Curvelo",BRT),"Velopark":("Velopark","Nova Santa Rita",BRT),"Tarumã":("Autódromo Internacional de Tarumã","Viamão",BRT),
"Londrina":("Autódromo Internacional Ayrton Senna","Londrina",BRT)}
# Stock Car Pro Series 2027 (Grupo Veloci calendar of 17 Dec 2026): sprint Saturday, main race Sunday; times estimated
stc=[("Chapecó","2027-03-07"),("Interlagos","2027-04-04"),("Brasília","2027-04-25"),("Goiânia","2027-05-09"),("Cuiabá","2027-05-23"),("Velocitta","2027-06-20"),
("Cascavel","2027-07-18"),("Goiânia","2027-08-15"),("Santa Cruz do Sul","2027-09-26"),("Curvelo","2027-10-24"),("Velopark","2027-11-21"),("Interlagos","2027-12-05")]
for i,(k,d) in enumerate(stc,1):
    c,city,tz=BRV[k]
    add("stockcar",i,k+(" (final)" if i==len(stc) else ""),c,city,"BR",tz,[("sprint",str(D(d)-dt.timedelta(days=1)),"10:30"),("feature",d,"13:00")])
# Copa Truck 2027 (organizer's calendar of 16 Dec 2026; Londrina still to be confirmed): qualifying Saturday, two races on the listed day; times estimated
ctr=[("Santa Cruz do Sul","2027-03-14"),("Cascavel","2027-04-11"),("Chapecó","2027-05-16"),("Interlagos","2027-06-06"),("Cuiabá","2027-07-04"),
("Tarumã","2027-08-22"),("Curvelo","2027-09-19"),("Londrina","2027-10-24"),("Goiânia","2027-12-12")]
for i,(k,d) in enumerate(ctr,1):
    c,city,tz=BRV[k]
    add("copatruck",i,k+(" (final)" if i==len(ctr) else ""),c,city,"BR",tz,[("quali",str(D(d)-dt.timedelta(days=1)),"14:00"),("race1",d,"12:30"),("race2",d,"13:05")])
# ---------- ELMS (added 2026-12-28) ----------
# European Le Mans Series 2027 (calendar of 3 Jul 2026, Portimão moved to 16 Oct on 22 Sep 2026); six 4-hour races.
# Race start times come from each race page on europeanlemansseries.com (track time) and are in official.json; the times here are only a fallback.
el=[("4 Hours of Barcelona","Circuit de Barcelona-Catalunya","Barcelona","ES","Europe/Madrid","2027-03-13","12:00"),
("4 Hours of Le Castellet","Circuit Paul Ricard","Le Castellet","FR","Europe/Paris","2027-05-01","17:00"),
("4 Hours of Imola","Autodromo Enzo e Dino Ferrari","Imola","IT","Europe/Rome","2027-07-04","14:00"),
("4 Hours of Spa-Francorchamps","Spa-Francorchamps","Stavelot","BE","Europe/Brussels","2027-08-22","13:00"),
("Goodyear 4 Hours of Silverstone","Silverstone","Silverstone","GB","Europe/London","2027-09-05","13:00"),
("4 Hours of Portimão","Algarve International Circuit","Portimão","PT","Europe/Lisbon","2027-10-16","14:30")]
for i,(n,c,city,cc,tz,d,t) in enumerate(el,1):
    add("elms",i,n,c,city,cc,tz,[("race",d,t)],len="4h")
# Pre-season and official tests (t=1). Dates official; daily start times estimated.
def test(s,n,c,city,cc,tz,days,hm):
    add(s,0,n,c,city,cc,tz,[(f"day{i+1}",d,hm) for i,d in enumerate(days)],t=1)
test("f1","Pre-season testing","Bahrain International Circuit","Sakhir","BH","Asia/Bahrain",["2027-02-24","2027-02-25","2027-02-26","2027-02-27"],"10:00")
test("motogp","Sepang Shakedown","Sepang International Circuit","Sepang","MY","Asia/Kuala_Lumpur",["2027-01-29","2027-01-30"],"10:00")
test("motogp","Sepang Test","Sepang International Circuit","Sepang","MY","Asia/Kuala_Lumpur",["2027-01-31","2027-02-01"],"10:00")
test("motogp","Buriram Test","Chang International Circuit","Buriram","TH","Asia/Bangkok",["2027-02-06","2027-02-07"],"10:00")
test("moto3","Jerez Test","Circuito de Jerez","Jerez","ES","Europe/Madrid",["2027-02-18","2027-02-19"],"09:00")
test("moto2","Jerez Test","Circuito de Jerez","Jerez","ES","Europe/Madrid",["2027-02-20","2027-02-21"],"09:00")
test("wsbk","Jerez Test","Circuito de Jerez","Jerez","ES","Europe/Madrid",["2027-01-20","2027-01-21"],"09:30")
test("wsbk","Portimão Test","Algarve International Circuit","Portimão","PT","Europe/Lisbon",["2027-01-27","2027-01-28"],"09:30")
test("wsbk","Phillip Island Test","Phillip Island Grand Prix Circuit","Phillip Island","AU","Australia/Melbourne",["2027-02-15","2027-02-16"],"10:00")
test("imsa","Roar Before the Rolex 24","Daytona International Speedway","Daytona Beach","US",ET,["2027-01-22","2027-01-23","2027-01-24"],"09:00")
test("elms","Prologue","Circuit de Barcelona-Catalunya","Barcelona","ES","Europe/Madrid",["2027-03-08","2027-03-09"],"09:00")
test("wec","Prologue","Lusail International Circuit","Lusail","QA","Asia/Qatar",["2027-03-21","2027-03-22"],"10:00")
test("indycar","Phoenix Open Test","Phoenix Raceway","Avondale","US",MT,["2027-02-23","2027-02-24"],"10:00")
test("indycar","Indy 500 Open Test","Indianapolis Motor Speedway (oval)","Indianapolis","US",ET,["2027-05-04","2027-05-05"],"09:00")
for e in ev:
    if e["n"] in("Monaco GP","24 Hours of Le Mans") : e["cl"]=1
ev.sort(key=lambda e:e["ss"][-1][1])
print(json.dumps(ev,ensure_ascii=False,separators=(",",":")))
