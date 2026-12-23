"""Zambia: figures typed from PIA's annual and quarterly reports.  Run: python tools/build_figures.py

PIA prints market statements in kwacha, and insurers only as market shares in pie charts. Shares were read from the
charts by eye; an insurer's premium here is its printed share x the printed market premium ("share x market" rows).
"""
import os

import kitlib as K

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
B = K.Book()
TL = {"life": "total", "non_life": "nl_total"}
ar = lambda y: f"data/raw/annual_report_{y}." + ("md" if y == 2019 else "pdf")
qr = lambda y, q: f"data/raw/insurance_report_{y}_Q{q}.pdf"
COLS = ["gross_premium", "ceded_premium", "net_premium", "net_earned_premium", "investment_income", "claims", "commission", "management_expenses", "profit_before_tax", "profit_after_tax", "total_assets"]
# year/quarter | file key | page | the columns above, kwacha
ST = {"non_life": """
2013 | 2014 | 24 | 1077239169 | 471848890 | 605390279 | . | 13964510 | 250339555 | 68169820 | 328519044 | 69391848 | 50274733 | 1014203665
2014 | 2014 | 24 | 1215814876 | 508503363 | 707311513 | . | 16205612 | 266252797 | 80546675 | 348333914 | 48579196 | 25586557 | 1116499004
2015 | 2016 | 43 | 1388884667 | 550080169 | 838804498 | . | 29190606 | 353392361 | 88468709 | 406805826 | 98776925 | 75865873 | 1330607460
2016 | 2016 | 43 | 1639711174 | 728029034 | 911682140 | . | 24416350 | 381013666 | 101906682 | 503030604 | 13484686 | -7445382 | 1514623412
2017 | 2017 | 43 | 1797317605 | 890534458 | 906783147 | . | 36472861 | 334314540 | 122289142 | 556567983 | 114888801 | 91433232 | 1852689729
2018 | 2019 | 13.3 | 1907626219 | 913800953 | 993825266 | . | 46626753 | 379588639 | 161091165 | 569296030 | 122719791 | 91780647 | 1922882820
2019 | 2020 | 51 | 2292072808 | 1102771906 | 1189300902 | . | 69012169 | 516190332 | 189698418 | 583193682 | 26940660 | -10072460 | 2259200575
2020 | 2021 | 66 | 2973682804 | 1687625888 | 1286056916 | 1219329307 | 60762508 | 595364218 | 199957564 | 686475539 | 139514992 | 101676956 | 2851169475
2021 | 2022 | 87 | 3513110188 | 1952154071 | 1560956116 | 1506223702 | 78340613 | 671102624 | 203539445 | 775884060 | 155492471 | 94378174 | 2892249311
2022 | 2022 | 87 | 3866783238 | 2204621130 | 1662162108 | 1688837208 | 82365256 | 734708439 | 271807984 | 904681099 | 155838575 | 83492592 | 4033594442
2023 | 2023 | 80 | 5039449529 | . | 2207299457 | 1965600395 | 198149673 | 883440064 | 300768510 | 1060129025 | 232076648 | 164517214 | 4376543968
2024 | Q2024.4 | 18 | 6486270215 | . | 2925836241 | 2413825248 | 158300089 | 1093791044 | 495526573 | 1096746355 | 231061999 | 140920171 | 6503121907
2025 | Q2025.4 | 20 | 6838602177 | . | 3626366394 | 3301402991 | 166678686 | 1304505307 | 443842778 | 1412331369 | 553299907 | 422567779 | 6915476779
2025.3 | Q2026.3 | 18 | 5250211981 | . | 2709026655 | 2373426159 | 124206227 | 1020183883 | 313021506 | 1049361622 | 334453296 | 253196995 | 6743855026
2026.3 | Q2026.3 | 18 | 5361120241 | . | 2892574540 | 2582793039 | 150652576 | 1135920034 | 404790247 | 1120701597 | 342590798 | 229829346 | 7311655344
""", "life": """
2013 | 2014 | 26 | 495798562 | 64426442 | 431372120 | . | 58292475 | 135130517 | 87926391 | 162657504 | 86547328 | 86167610 | 765240993
2014 | 2014 | 26 | 619823611 | 105648552 | 514175059 | . | 76897204 | 206704604 | 89599274 | 185050831 | 49543826 | 50045956 | 918534450
2015 | 2016 | 46 | 717683044 | 69803251 | 647879793 | . | . | 307364709 | 101054237 | 241324655 | 107178573 | 106737832 | 1082051830
2016 | 2017 | 46 | 815167927 | 186795300 | 628372627 | . | . | 343905966 | 101936500 | 325052644 | 25669803 | 24687467 | 1302924640
2017 | 2017 | 46 | 941589995 | 171451931 | 770138064 | . | . | 362072184 | 136184310 | 336408407 | 58953670 | 51541652 | 1430369061
2018 | 2019 | 13.3 | 1275228870 | 253863777 | 1021365093 | . | . | 473220247 | 172637631 | 501592782 | -9532662 | -16039174 | 1673136216
2019 | 2020 | 54 | 1464723453 | 292237653 | 1172485800 | . | . | 571172417 | 202378588 | 567051377 | 47776502 | 43726252 | 1822685365
2020 | 2021 | 71 | 1594819419 | 327124596 | 1267694823 | . | 194926969 | 735390611 | 223978816 | 661866950 | 79073121 | 52978398 | 2539974015
2021 | 2021 | 71 | 1830785995 | 342243692 | 1488542303 | . | 292385410 | 1064866865 | 343663921 | 702118190 | 52048916 | 45268321 | 2948592751
2022 | 2023 | 85 | 2166104474 | 325477554 | 1840626920 | . | 296164596 | 1114230994 | 408118607 | 820970264 | 88071894 | 145462012 | 3442688506
2023 | 2023 | 85 | 2600801891 | 350840041 | 2249961850 | . | 428523132 | 1474518673 | 402597359 | 1266140480 | 111781879 | 117814346 | 4167117065
2024 | Q2025.4 | 16 | 3130225890 | 213365406 | 2916860484 | 2916860484 | 537564799 | 1601745842 | 420492158 | 1319797659 | . | . | 4652864917
2025 | Q2025.4 | 16 | 3617629518 | 326857857 | 3290771661 | 3290771661 | 733576526 | 1963971984 | 497638215 | 1433670798 | . | . | 5709323703
2025.3 | Q2026.3 | 14 | 2776342743 | 316608003 | 2459734740 | . | 503422492 | 1492596353 | 372806339 | 1086307009 | . | . | 5578342775
2026.3 | Q2026.3 | 14 | 3414026852 | 477327181 | 2936699671 | . | 646645127 | 1616158912 | 488080422 | 1314468536 | . | . | 6943475423
"""}
GWP = {}


def src(k):
    if k.startswith("Q"):
        y, q = k[1:].split(".")
        return qr(int(y), int(q))
    return ar(int(k))


for seg, t in ST.items():
    for l in t.strip().split("\n"):
        yq, k, page, *v = [x.strip() for x in l.split("|")]
        y, q = (int(yq.split(".")[0]), int(yq.split(".")[1])) if "." in yq else (int(yq), 4)
        v = [None if x == "." else float(x) for x in v]
        assert len(v) == len(COLS), l
        d = dict(zip(COLS, v))
        GWP[seg, y, q] = d["gross_premium"]
        if d["ceded_premium"] is None:
            d["ceded_premium"] = d["gross_premium"] - d["net_premium"]
        else:
            B.check(f"{seg} {yq} net premium", d["gross_premium"] - d["ceded_premium"], d["net_premium"], 0.002)
        for m, x in d.items():
            B.add(y, y, seg, "_market", "", m.replace("_", " "), TL[seg], m, x, src(k), page, "Statement of comprehensive income / financial position", q)
# IFRS 17 lines, audited, from the 2025 annual report
for seg, page, rows in (("non_life", 94, {"insurance_revenue": (6009791327, 6663575597), "insurance_service_expenses": (5217742232, 3053824005), "insurance_service_result": (741215311, 1189274021)}),
                        ("life", 100, {"insurance_revenue": (2639877067, 2938419831), "insurance_service_expenses": (2204405026, 2304780914), "insurance_service_result": (288606851, 421070414), "profit_before_tax": (226369558, 524527705), "profit_after_tax": (272383456, 436360927)})):
    for m, v in rows.items():
        for y, x in zip((2024, 2025), v):
            B.add(2025, y, seg, "_market", "", m.replace("_", " "), TL[seg], m, x, ar(2025), page, "IFRS 17 statement (audited)")

# classes, 2016, in kwacha
NL16 = [("Property", "nl_property"), ("Accident", "nl_accident"), ("Guarantee", "nl_bonds"), ("Engineering", "nl_engineering"), ("Motor", "nl_motor"), ("Marine", "nl_marine_aviation"), ("Miscellaneous", "nl_other"), ("Agriculture", "nl_agriculture")]
L16 = [("Life (individual and group)", "individual_life"), ("Health", "health"), ("Fund", "other_life"), ("Microinsurance", "other_life")]
for seg, cols, page, m, v, tot in (
        ("non_life", NL16, 43, "gross_premium", (449127745.85, 172929524.06, 42084867.83, 143880727.59, 716825244.58, 30142417.20, 34112633.64, 50608014.12), 1639711174.87),
        ("non_life", NL16, 43, "ceded_premium", (372550344.93, 94593039.02, 14205578.49, 94987889.84, 90547999.50, 16908512.45, 15250147.54, 28985522.23), 728029034),
        ("non_life", NL16, 43, "net_earned_premium", (74691722.67, 77552936.39, 24811348.14, 43340201.89, 614388874.94, 12692151.03, 17402111.29, 20474600.51), 885353946.86),
        ("non_life", NL16, 43, "claims", (30062568.62, 31178269.97, 2805320.45, 13455398.66, 280100962.13, 5847670.35, 7568323.83, 9995151.99), 381013666),
        ("non_life", NL16, 43, "management_expenses", (70368630.11, 41365439.47, 14815991.22, 40611769.05, 286515683.50, 10668073.41, 23017580.50, 15667436.73), 503030604),
        ("life", L16, 48, "gross_premium", (595418722.31, 211920591.41, 7188518.04, 640095.25), 815167927),
        ("life", L16, 48, "ceded_premium", (112678558.15, 74116741.85, 0, 0), 186795300),
        ("life", L16, 48, "net_earned_premium", (448508402.71, 132841981.90, 7246663.84, 674208.55), 589271257),
        ("life", L16, 48, "claims", (240062231.60, 98377900.05, 5399451.11, 66383.24), 343905966),
        ("life", L16, 48, "commission", (76193040.28, 3652298.43, 43286.54, 7599.75), 79896225),
        ("life", L16, 48, "management_expenses", (294475674.61, 21724430.74, 7220172.53, 1632366.12), 325052644)):
    B.check(f"2016 {seg} classes {m}", sum(v), tot, 0.001)
    for (p, line), x in zip(cols, v):
        B.add(2016, 2016, seg, "_market", "", p, line, m, x, ar(2016), page, "Performance per class of business")
    if m == "net_earned_premium":
        B.add(2016, 2016, seg, "_market", "", "Net premiums after change in fund", TL[seg], m, tot, ar(2016), page, "Performance per class of business")
# classes from printed percentages of the market
P, M, AC, EN, TR, LI, GU, AG, OT = "nl_property nl_motor nl_accident nl_engineering nl_marine_aviation nl_liability nl_bonds nl_agriculture nl_other".split()
CS = [("non_life", 2013, 2014, 23, [(M, 40), (P, 27), (EN, 7), (AC, 15), (TR, 4)]), ("non_life", 2014, 2014, 23, [(M, 43), (P, 26), (EN, 10), (AC, 9), (TR, 4), (LI, 2), (GU, 2), (OT, 4)]),
      ("non_life", 2021, 2021, 65, [(P, 39.2), (M, 35.1), (AC, 8), (EN, 6), (TR, 3), (AG, 3), (OT, 3), (GU, 2.2), (LI, 1)]), ("non_life", 2022, 2022, 86, [(P, 39.7), (M, 33.5), (AC, 6.77), (EN, 6.11), (AG, 5.14), (TR, 2.6), (OT, 2.7), (GU, 2.47), (LI, .94)]),
      ("non_life", 2023, 2023, 79, [(P, 39), (M, 34), (AC, 7), (OT, 7), (EN, 6), (TR, 3), (GU, 2), (LI, 1)]), ("non_life", 2025, 2025, 91, [(P, 34.3), (M, 26.5), (TR, 15.4), (OT, 10.4), (AC, 6.8), (EN, 4.7), (GU, 1.7), (LI, .2)]),
      ("life", 2013, 2014, 26, [("individual_life", 67), ("health", 12), ("other_life", 21)]), ("life", 2014, 2014, 26, [("individual_life", 70), ("health", 14), ("other_life", 16)]), ("life", 2015, 2016, 47, [("individual_life", 62), ("health", 18), ("other_life", 20)]),
      ("life", 2021, 2021, 70, [("individual_life", 50), ("health", 43), ("funeral", 3), ("credit_life", 1), ("other_life", 3)]), ("life", 2022, 2022, 90, [("individual_life", 48), ("health", 43), ("credit_life", 4), ("funeral", 3), ("other_life", 2)]),
      ("life", 2023, 2023, 84, [("individual_life", 53), ("health", 45), ("other_life", 2)]), ("life", 2025, 2025, 98, [("individual_life", 54), ("health", 30), ("investments", 8), ("annuities", 8)])]
REV = {("non_life", 2025): 6663575597, ("life", 2025): 2938419831}
for seg, y, rep, page, v in CS:
    if y != 2013 or seg == "life":
        B.check(f"class shares {seg} {y}", sum(x for _, x in v), 100, 0.006, 0.1)
    m = "insurance_revenue" if y == 2025 else "gross_premium"
    for line, x in v:
        B.add(y, y, seg, "_market", "", line.replace("nl_", "").replace("_", " "), line, m, x / 100 * (REV.get((seg, y)) or GWP[seg, y, 4]), ar(rep), page, "Premium per class of business: printed share x market")

# insurers: printed market shares, %
L = {2013: (2013, 37, "sanlam 33.29 madison 25.41 zsic 20.72 prudential 11.42 absa 6.78 hollard 1.04 blue 1.00 onelife 0.34"), 2014: (2014, 27, "sanlam 36 madison 21 zsic 21 prudential 15 absa 6 hollard 1"),
     2015: (2015, 24, "sanlam 33 zsic 21 madison 19 prudential 12 absa 6 onelife 4 liberty 3 focus 1 hollard 1"), 2016: (2016, 52, "sanlam 29 madison 21 zsic 15 prudential 13 onelife 8 liberty 5 absa 5 focus 2 hollard 2"),
     2017: (2017, 50, "sanlam 34 madison 16 prudential 15 zsic 13 onelife 7 liberty 6 absa 6 hollard 2 focus 1"), 2019: (2019, "fig 12", "sanlam 31 prudential 17 madison 13 zsic 11 ses 10 liberty 8 absa 5 onelife 4 hollard 2"),
     2020: (2020, 58, "sanlam 30.48 prudential 17.70 ses 12.42 madison 12.24 zsic 8.26 liberty 7.67 onelife 4.50 absa 4.06 hollard 2.68"), 2021: (2021, 79, "sanlam 25 prudential 21 madison 12 ses 11 zsic 9 liberty 8 onelife 6 absa 5 hollard 3"),
     2022: (2022, 85, "prudential 28 sanlam 18 madison 11 zsic 10 onelife 10 ses 9 liberty 7 absa 4 hollard 3"), 2023: (2023, 77, "prudential 28.0 sanlam 15.2 madison 11.4 onelife 10.6 ses 10.1 zsic 9.8 liberty 7.7 absa 3.7 hollard 3.5 best 0.2"),
     2024: ("Q2024.4", 17, "prudential 27.6 sanlam 17.0 ses 11.3 madison 11.2 onelife 9.0 zsic 8.6 liberty 7.9"), 2025: ("Q2025.4", 19, "prudential 28 sanlam 15 madison 12 ses 11 onelife 11 zsic 8 liberty 8 hollard 6 best 1"),
     2026.3: ("Q2026.3", 17, "prudential 28 sanlam 18 madison 13 ses 11 onelife 11 zsic 7 hollard 6")}
G = {2013: (2013, 32, "picz 24.7 madison 21.8 zsic 16.5 nico 10.2 goldman 6.7 hollard 5.2 diamond 5.1 phoenix 2.5 mayfair 2.2 meanwood 1.4 african_grey 1.3 advantage 1.2 a_plus 0.4 focus 0.4 general_alliance 0.3"),
     2014: (2014, 27, "picz 23 zsic 17 madison 16 nico 14 hollard 7 goldman 6 diamond 4 mayfair 3 phoenix 2 meanwood 2 african_grey 2 advantage 1 focus 1 a_plus 1 general_alliance 1"),
     2015: (2015, 24, "picz 23 nico 15.1 madison 15.0 zsic 13.0 hollard 7.3 goldman 5.9 diamond 4.1 phoenix 3.2 mayfair 3.1 meanwood 3.0 african_grey 2.3 focus 2.2 advantage 1.0 a_plus 1.0 african_pride 0.5 general_alliance 0.4"),
     2016: (2016, 51, "picz 21.3 zsic 15.3 nico 14.3 madison 13.0 hollard 7.8 goldman 6.0 diamond 3.5 mayfair 3.2 phoenix 3.0 meanwood 2.3 african_grey 2.1 focus 1.5 african_pride 1.4 advantage 1.1 general_alliance 0.9 golden_lotus 0.9 a_plus 0.9 innovate 0.5 savenda 0.3 acacia 0.3 veritas 0.2 ultimate 0.2"),
     2017: (2017, 51, "picz 23.3 madison 14.2 zsic 13.9 nico 13.1 hollard 7.4 mayfair 5.6 goldman 4.5 phoenix 2.7 diamond 2.5 meanwood 2.4 african_grey 1.9 african_pride 1.7 advantage 1.2 focus 1.2 a_plus 0.9 general_alliance 0.9 innovate 0.8 golden_lotus 0.7 savenda 0.6 acacia 0.3 veritas 0.2 ultimate 0.2"),
     2019: (2019, "fig 11", "picz 25 madison 15 mayfair 12 nico 11 zsic 11 hollard 8 goldman 4 african_pride 2 golden_lotus 2 phoenix 2 a_plus 1 advantage 1 african_grey 1 general_alliance 1 innovate 1 savenda 1 ultimate 1"),
     2020: (2020, 57, "picz 27.40 zsic 12.54 madison 11.80 nico 11.51 mayfair 10.40 hollard 7.28 goldman 3.65 african_pride 2.36 swan 2.24 phoenix 1.68 advantage 1.52 general_alliance 1.44 golden_lotus 1.41 a_plus 1.21 savenda 1.16 african_grey 1.11 innovate 0.84 adelvis 0.26 veritas 0.18"),
     2021: (2021, 78, "picz 30 nico 13 zsic 12 hollard 8 madison 8 mayfair 8 african_pride 3 goldman 3 swan 3 phoenix 2 golden_lotus 2 general_alliance 1 advantage 1 a_plus 1 savenda 1 african_grey 1 innovate 1"),
     2022: (2022, 84, "picz 31 zsic 15 nico 13 hollard 9 madison 7 mayfair 4 swan 4 goldman 3 african_pride 3 golden_lotus 2 phoenix 1 advantage 1 general_alliance 1 a_plus 1 african_grey 1 savenda 1 innovate 1 adelvis 1"),
     2023: (2023, 76, "picz 30.8 zsic 16.4 nico 10.0 hollard 8.3 swan 7.2 madison 5.9 mayfair 4.5 african_pride 3.5 goldman 2.8 savenda 1.9 golden_lotus 1.6 phoenix 1.3 a_plus 1.0 advantage 0.9 general_alliance 0.8 discover 0.8 african_grey 0.7 innovate 0.4 adelvis 0.4 klapton 0.3 veritas 0.3 indigo 0.2"),
     2024: ("Q2024.4", 21, "picz 27.8 zsic 14.3 nico 12.2 hollard 8.0 swan 7.1 madison 6.6 goldman 5.5 mayfair 5.0 african_pride 3.2"),
     2025: ("Q2025.4", 23, "picz 27 zsic 13 nico 11 hollard 9 goldman 8 madison 6 mayfair 5 swan 5 african_pride 3"), 2026.3: ("Q2026.3", 21, "picz 25 zsic 12 hollard 11 nico 9 goldman 8 swan 7 madison 6 mayfair 5 golden_lotus 3")}
for seg, D, suf in (("life", L, "life"), ("non_life", G, "general")):
    for yq, (k, page, t) in D.items():
        y, q = int(yq), 3 if yq != int(yq) else 4
        w = t.split()
        assert len(w) % 2 == 0
        sh = {a: float(b) for a, b in zip(w[::2], w[1::2])}
        s = sum(sh.values())
        full = y not in (2024, 2025, 2026)
        if full or seg == "life" and y == 2025:
            B.check(f"insurer shares {seg} {yq}", s, 100, 0.021, 0.1)
        for c, x in sh.items():
            B.add(y, y, seg, f"{c}_{suf}_zm", c, "share x market", TL[seg], "gross_premium", x / 100 * GWP[seg, y, q], src(str(k)), page, "Market share chart: printed share x market premium", q)
            B.add(y, y, seg, f"{c}_{suf}_zm", c, "Market share", TL[seg], "market_share_pct", x, src(str(k)), page, "Market share chart", q)
B.save(os.path.join(ROOT, "reference", "figures.csv"))
