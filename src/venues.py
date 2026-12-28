"""Location (lat, lon) and kind for venues that have no circuit outline. Used by build.py for the location card."""
LL = {
"Chichester":(50.86,-0.76),"Colorado Springs":(38.84,-105.04),"Douglas":(54.15,-4.48),"Nuremberg":(49.43,11.12),
"São Paulo":(-23.51,-46.64),"Sanya":(18.25,109.5),"Berlin":(52.47,13.40),"Tokyo":(35.62,139.78),"Detroit":(42.33,-83.05),
"Long Beach":(33.76,-118.19),"Markham":(43.86,-79.34),"Arlington":(32.75,-97.09),"St. Petersburg":(27.77,-82.63),
"Adelaide":(-34.93,138.62),"Afyonkarahisar":(38.76,30.54),"Almonte":(37.26,-6.52),"Arnhem":(51.98,5.91),
"Bariloche":(-41.13,-71.31),"Darwin":(-12.46,130.84),"Foxhill":(51.52,-1.75),"Loket":(50.19,12.75),"Lommel":(51.23,5.31),
"Montevarchi":(43.52,11.57),"Mérida":(38.92,-6.34),"Payerne":(46.82,6.94),"Pietramurata":(46.02,10.94),
"Riola Sardo":(39.99,8.54),"Shanghai":(31.23,121.47),"St. Jean d'Angély":(45.95,-0.52),"Teutschenthal":(51.45,11.80),
"Uddevalla":(58.35,11.94),"Ziyang":(30.13,104.63),"Águeda":(40.57,-8.45),"Ķegums":(56.74,24.72),"San Diego":(32.72,-117.16),
"Bathurst":(-33.45,149.56),"Townsville":(-19.26,146.82),"Christchurch":(-43.53,172.64),"Gold Coast":(-28.0,153.43),
"Anaheim":(33.80,-117.88),"Pittsburgh":(40.45,-80.0),"San Antonio":(29.42,-98.49),"Denver":(39.74,-105.02),
"Foxborough":(42.09,-71.26),"Indianapolis":(39.76,-86.16),"Seattle":(47.60,-122.33),"Baltimore":(39.28,-76.62),
"East Rutherford":(40.81,-74.07),"Tampa":(27.98,-82.50),"Salt Lake City":(40.76,-111.85),"Glendale":(33.53,-112.26),
"Le Mans":(47.95,0.22),"Concepción":(-36.83,-73.05),"Encarnación":(-27.33,-55.87),"Jeddah":(21.54,39.17),
"Jyväskylä":(62.24,25.75),"Knoxville":(35.96,-83.92),"Lamia":(38.90,22.43),"Las Palmas":(28.12,-15.43),
"Monte Carlo":(43.74,7.42),"Naivasha":(-0.72,36.43),"Rijeka":(45.33,14.44),"Rome":(41.9,12.5),"Scotland":(56.5,-4.2),
"Tartu":(58.38,26.72),"Toyota City":(35.08,137.16),"Umeå":(63.83,20.26),"Nürburg":(50.33,6.95),
"Loulé":(37.14,-8.02),"Portimão":(37.23,-8.63),
"Chapecó":(-27.10,-52.62),"Brasília":(-15.77,-47.90),"Cuiabá":(-15.60,-56.10),"Mogi Guaçu":(-22.37,-46.94),"Cascavel":(-24.96,-53.46),
"Santa Cruz do Sul":(-29.72,-52.43),"Curvelo":(-18.76,-44.43),"Nova Santa Rita":(-29.85,-51.28),"Viamão":(-30.08,-51.02),"Londrina":(-23.31,-51.16),"Marrakech":(31.63,-7.99),
}
# exact spots (stadiums, street circuits, road courses) so the zoomable map lands on the venue
EXACT = {
"Angel Stadium":(33.8003,-117.8827),"Snapdragon Stadium":(32.7831,-117.1192),"Alamodome":(29.4170,-98.4789),
"Raymond James Stadium":(27.9759,-82.5033),"State Farm Stadium":(33.5276,-112.2626),"Ford Field":(42.3400,-83.0456),
"AT&T Stadium":(32.7473,-97.0945),"Lucas Oil Stadium":(39.7601,-86.1639),"Lumen Field":(47.5952,-122.3316),
"Gillette Stadium":(42.0909,-71.2643),"M&T Bank Stadium":(39.2780,-76.6227),"MetLife Stadium":(40.8128,-74.0742),
"Acrisure Stadium":(40.4468,-80.0158),"Empower Field at Mile High":(39.7439,-105.0201),"Rice-Eccles Stadium":(40.7600,-111.8489),
"Streets of Long Beach":(33.7650,-118.1890),"Streets of St. Petersburg":(27.7680,-82.6290),"Streets of Detroit":(42.3290,-83.0420),
"Streets of Arlington":(32.7480,-97.0870),"Adelaide Street Circuit":(-34.9275,138.6170),"Surfers Paradise Street Circuit":(-28.0000,153.4290),
"Reid Park Street Circuit":(-19.2700,146.8100),"Mount Panorama Circuit":(-33.4480,149.5560),"Ruapuna Raceway":(-43.5280,172.3810),
"Circuit de la Sarthe":(47.9560,0.2070),"Snaefell Mountain Course":(54.1650,-4.4810),"Norisring":(49.4280,11.1230),
"Tempelhof Airport Street Circuit":(52.4730,13.4030),"Anhembi Sambadrome Circuit":(-23.5150,-46.6380),
"Naval Base Coronado Street Course":(32.6990,-117.2150),"Tokyo Street Circuit":(35.6300,139.7920),
"Pikes Peak Highway":(38.8800,-105.0400),"Goodwood hill":(50.8960,-0.7470),
}
ROADS = {"Snaefell Mountain Course","Circuit de la Sarthe","Mount Panorama Circuit"}
def kind(e):
    s, c = e["s"], e["c"]
    if s == "wrc": return "rally"
    if s == "dakar": return "raid"
    if s == "supercross": return "stadium"
    if s == "mxgp": return "mx"
    if c in ("Pikes Peak Highway", "Goodwood hill"): return "hill"
    if c in ROADS: return "roads"
    if c == "Ruapuna Raceway" or s in ("stockcar", "copatruck"): return "circuit"
    return "street"
def attach(e):
    """Add ll (and ll2 for a point-to-point route) and k to an event without a map. Returns False if the city is unknown."""
    if "→" in e.get("city", ""):
        a, b = [x.strip() for x in e["city"].split("→")]
        e["ll"], e["ll2"] = LL[a], LL[b]
    elif e["c"] in EXACT: e["ll"] = EXACT[e["c"]]; e["x"] = 1
    elif e.get("city") in LL: e["ll"] = LL[e["city"]]
    else: return False
    e["k"] = kind(e); return True
