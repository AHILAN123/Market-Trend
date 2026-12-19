#!/usr/bin/env python3
"""Write official_india_series.csv: Government of India figures transcribed from official documents.

PLFS is not here: build_india_world_panel.py pulls it from the MoSPI API. All figures were read from the
documents named in source_url on 2026-12-19. Arithmetic checks (male+female=total; new-ceased+rejoined=net)
run on every build. Run: .venv/bin/python -I make_official_india_series.py
"""
import csv, os

ACCESS = "2026-12-19"
HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ["series_id", "series_name", "geography", "period", "value", "unit", "status", "source_title",
        "source_org", "source_url", "source_grade", "access_date", "notes"]
rows = []


def add(sid, name, period, value, unit, title, org, url, notes, status="observed", grade="A"):
    rows.append(dict(zip(COLS, [sid, name, "India", period, value, unit, status, title, org, url, grade, ACCESS,
                                "basis=GOI_NATIONAL; " + notes])))


# ---- 1. NSS 66th and 68th rounds: Report 554, Statements 6.3 and 6.5 (published per 1000) ------------------
U554 = "https://mospi.gov.in/sites/default/files/publication_reports/nss_report_554_31jan14.pdf"
T554 = "NSS Report No. 554: Employment and Unemployment Situation in India, 2011-12"
CELLS = [("R_M", "rural male"), ("R_F", "rural female"), ("U_M", "urban male"), ("U_F", "urban female")]
S63 = {  # education: cell -> (2009-10 PS+SS, 2009-10 CWS, 2011-12 PS+SS, 2011-12 CWS)
    ("DIPLOMA", "diploma/certificate course"): [(90, 90, 82, 98), (331, 331, 192, 225), (53, 58, 51, 65), (94, 100, 102, 111)],
    ("GRADPLUS", "graduate & above"): [(63, 81, 72, 79), (204, 251, 190, 204), (43, 48, 51, 58), (127, 138, 127, 139)],
    ("SECPLUS", "secondary & above"): [(35, 48, 36, 48), (118, 143, 97, 123), (36, 42, 40, 47), (122, 137, 103, 116)]}
NSSN = ("NSS quinquennial round, Jul-Jun survey year; published per 1000, shown here as %. 'graduate & above' pools graduates and "
        "postgraduates (PLFS splits them). Report gives sex x sector cells only, no all-persons rate. Sample design differs from PLFS: "
        "treat 2011-12 to 2017-18 as a break.")
for (ec, el), cells in S63.items():
    for (cc, cl), v in zip(CELLS, cells):
        for per, st, x in [("2009-10", "PSSS", v[0]), ("2009-10", "CWS", v[1]), ("2011-12", "PSSS", v[2]), ("2011-12", "CWS", v[3])]:
            add(f"GOI_NSS_UR_{st}_Y15PLUS_{ec}_{cc}", f"NSS unemployment rate, {'usual status (PS+SS)' if st == 'PSSS' else 'current weekly status'}, age 15+, {el}, {cl}",
                per, round(x / 10, 1), "%", T554 + ", Statement 6.3", "NSSO, MoSPI", U554, NSSN)
S65 = {("DIPLOMA", "diploma/certificate"): (159, 300, 125, 173), ("GRADPLUS", "graduate & above"): (191, 296, 163, 234),
       ("SECPLUS", "secondary & above"): (81, 155, 117, 198), ("ALLEDU", "all levels"): (50, 48, 81, 131)}
for (ec, el), v in S65.items():
    for (cc, cl), x in zip(CELLS, v):
        add(f"GOI_NSS_UR_PSSS_Y15_29_{ec}_{cc}", f"NSS unemployment rate, usual status (PS+SS), age 15-29, {el}, {cl}", "2011-12",
            round(x / 10, 1), "%", T554 + ", Statement 6.5", "NSSO, MoSPI", U554, NSSN)

# ---- 2. Labour Bureau EUS, rounds 2-6 ----------------------------------------------------------------------
UEUS = "https://dge.gov.in/sites/default/files/2024-05/EUS_2016-17.pdf"
TEUS = "Report on Sixth Annual Employment-Unemployment Survey (2016-17)"
EUSN = "Labour Bureau EUS, a different survey from NSS/PLFS (own sample and fieldwork); do not chain to PLFS."
EUS = {"2011-12": ((3.4, 5.0, 3.8), (2.9, 4.7, 3.3)), "2012-13": ((4.4, 5.7, 4.7), (3.5, 5.3, 4.0)),
       "2013-14": ((4.7, 5.5, 4.9), (2.9, 4.9, 3.4)), "2015-16": ((5.1, 4.9, 5.0), (3.4, 4.4, 3.7)),
       "2016-17": ((5.2, 6.1, 5.4), (3.5, 5.3, 3.9))}
for per, (ups, upss) in EUS.items():
    for st, sl, trip, where in [("UPS", "usual principal status", ups, "Figure 1.5"), ("PSSS", "usual principal+subsidiary status", upss, "Table 1.7")]:
        for (sc, sn), x in zip([("R", "rural"), ("U", "urban"), ("RU", "rural+urban")], trip):
            add(f"GOI_EUS_UR_{st}_Y15PLUS_ALLEDU_{sc}_T", f"Labour Bureau EUS unemployment rate, {sl}, age 15+, {sn}, persons", per, x, "%",
                f"{TEUS}, {where}", "Labour Bureau, Ministry of Labour & Employment", UEUS,
                EUSN + (" UPS ignores subsidiary work, so it reads higher than PS+SS." if st == "UPS" else ""))
for sid, nm, x in [("Y18_24_ALLEDU", "age 18-24, all levels", 20.8), ("Y25_29_ALLEDU", "age 25-29, all levels", 9.2),
                   ("Y18_24_GRADPLUS", "age 18-24, graduate & above", 22.4), ("Y25_29_GRADPLUS", "age 25-29, graduate & above", 19.4)]:
    add(f"GOI_EUS_UR_UPS_{sid}_RU_T", f"Labour Bureau EUS unemployment rate, usual principal status, {nm}", "2016-17", x, "%", TEUS,
        "Labour Bureau, Ministry of Labour & Employment", UEUS,
        EUSN + " Rates by education appear only in this round's published text; Volume I of earlier rounds does not tabulate them.")

# ---- 3. AISHE: programme-wise and discipline-wise enrolment and out-turn -----------------------------------
B = "https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/"
AURL = {"2012-13": B + "2025/06/20250604192794875.pdf", "2013-14": B + "2025/06/202506041593835380.pdf",
        "2014-15": B + "2025/06/202506041473712372.pdf", "2015-16": B + "2025/06/20250604868258281.pdf",
        "2016-17": B + "2025/06/20250604257561305.pdf", "2017-18": B + "2025/06/202506041358047572.pdf",
        "2018-19": B + "2025/06/20250604802450485.pdf", "2019-20": B + "2025/06/20250604434323531.pdf",
        "2020-21": B + "2025/06/202506041612700081.pdf", "2021-22": B + "2025/06/2025060466438560.pdf",
        "2022-23": B + "2026/07/20260708401535366.pdf", "2023-24": B + "2026/07/202607131602421770.pdf"}
Y = list(AURL)
# (male, female, total) by year; None = not tabulated in that year's report
AISHE = {
    ("BTECH_ENROL", "B.Tech. enrolment", "Table 11"): [(1283621, 506793, 1790414), (1530747, 584408, 2115155), (1605174, 594039, 2199213),
        (1598649, 583221, 2181870), (1581940, 590194, 2172134), (1534358, 585584, 2119942), (1529884, 595159, 2125043), (1536131, 611831, 2147962),
        (1654260, 666565, 2320825), (1786271, 728992, 2515263), (1896391, 800385, 2696776), (2059888, 901816, 2961704)],
    ("BE_ENROL", "B.E. enrolment", "Table 11"): [(1169570, 471997, 1641567), (1354269, 541884, 1896153), (1406298, 561809, 1968107),
        (1432979, 570043, 2003022), (1361435, 552190, 1913625), (1296935, 523220, 1820155), (1170935, 474971, 1645906), (1062394, 433689, 1496083),
        (960510, 382350, 1342860), (955689, 374380, 1330069), (921575, 390769, 1312344), (931202, 429896, 1361098)],
    ("BTECH_OUTTURN", "B.Tech. out-turn (passed)", "Table 34"): [(247535, 116037, 363572), (280829, 131875, 412704), (303628, 140844, 444472),
        (306331, 138199, 444530), (310898, 135628, 446526), (297606, 129219, 426825), (298851, 128675, 427526), (308880, 132976, 441856),
        (337968, 142082, 480050), (360331, 149029, 509360), (359796, 149907, 509703), (375645, 157068, 532713)],
    ("BE_OUTTURN", "B.E. out-turn (passed)", "Table 34"): [(224233, 105786, 330019), (248615, 113915, 362530), (245887, 119750, 365637),
        (268323, 128890, 397213), (296369, 142697, 439066), (293624, 142297, 435921), (265805, 125648, 391453), (246126, 118489, 364615),
        (242713, 102388, 345101), (239989, 97264, 337253), (212470, 87347, 299817), (201540, 85199, 286739)],
    ("UG_COMPENG_ENROL", "UG enrolment, Computer Engineering (Engineering & Technology)", "Table 12"): [(347495, 285535, 633030),
        (392517, 332396, 724913), (402050, 341941, 743991), (418315, 346484, 764799), (451282, 350811, 802093), (483814, 352460, 836274),
        (527252, 353097, 880349), (578877, 356393, 935270), (691486, 390195, 1081681), (825413, 428335, 1253748), (1000914, 505148, 1506062),
        (1182282, 604567, 1786849)],
    ("UG_IT_ET_ENROL", "UG enrolment, Information Technology (Engineering & Technology)", "Table 12"): [(118653, 102963, 221616),
        (120074, 106752, 226826), (104697, 95530, 200227), (99204, 87015, 186219), (100853, 82515, 183368), (105120, 79636, 184756),
        (110751, 77211, 187962), (122048, 78655, 200703), (141606, 63036, 204642), (87688, 51382, 139070), (139371, 75020, 214391),
        (152160, 83432, 235592)],
    ("UG_ITCOMP_NONET_ENROL", "UG enrolment, IT & Computer (outside Engineering & Technology, e.g. BCA, B.Sc.)", "Table 12"): [
        (354847, 254501, 609348), (353162, 282716, 635878), (382713, 300433, 683146), (385048, 297372, 682420), (395824, 291403, 687227),
        (425399, 303205, 728604), (441062, 306265, 747327), (459381, 307865, 767246), (533445, 344492, 877937), (579083, 348928, 928011),
        (686486, 411931, 1098417), (822288, 521612, 1343900)],
    ("UG_COMPENG_OUTTURN", "UG out-turn, Computer Engineering (Engineering & Technology)", "Table 35"): [(81331, 64057, 145388),
        (81775, 71402, 153177), (80745, 77336, 158081), (81298, 79236, 160534), (78997, 82863, 161860), (74867, 79613, 154480),
        (80209, 76361, 156570), (93344, 78983, 172327), (121756, 83874, 205630), (133769, 83696, 217465), (146537, 85759, 232296),
        (171024, 91384, 262408)],
    ("UG_IT_ET_OUTTURN", "UG out-turn, Information Technology (Engineering & Technology)", "Table 35"): [None, (30375, 26028, 56403),
        (26985, 27416, 54401), (24474, 26143, 50617), (21308, 23937, 45245), (18978, 20446, 39424), (18912, 18292, 37204), (21754, 18742, 40496),
        (28191, 14276, 42467), None, None, (27617, 15994, 43611)],
    ("UG_ITCOMP_NONET_OUTTURN", "UG out-turn, IT & Computer (outside Engineering & Technology)", "Table 35"): [(134445, 119492, 253937),
        (97125, 83065, 180190), (96984, 85277, 182261), (92842, 84660, 177502), (80689, 83550, 164239), (77784, 80324, 158108),
        (78906, 81194, 160100), (87974, 83320, 171294), (117985, 92512, 210497), (149775, 108428, 258203), (153386, 107380, 260766),
        (131900, 94926, 226826)]}
AN = "Counts of institutions that responded to AISHE ('based on actual response'), not grossed up; response coverage varies by year."
tot = {}
for (code, name, tab), vals in AISHE.items():
    assert len(vals) == len(Y), code
    for y, v in zip(Y, vals):
        if v is None:
            continue
        assert v[0] + v[1] == v[2], (code, y, v)
        tot[code, y] = v[2]
        t = "Table 36" if (tab == "Table 35" and y == "2023-24") else tab
        extra = ""
        if code.endswith("ENROL") and code[:2] in ("BT", "BE") and y == "2023-24":
            extra = " All modes. AISHE 2023-24 is internally inconsistent: Table 11 regular-mode B.Tech.+B.E. sums to 4,291,797 but its Box 14 prints 4,415,836."
        if "IT_ET_OUTTURN" in code:
            extra = " Not tabulated separately in 2012-13, 2021-22 and 2022-23."
        add(f"GOI_AISHE_{code}", f"AISHE {name}", y, v[2], "students", f"AISHE Final Report {y}, {t}", "Ministry of Education", AURL[y],
            AN + f" Male {v[0]}, female {v[1]}." + extra)
for y in Y:
    for what in ("ENROL", "OUTTURN"):
        add(f"GOI_AISHE_BTECH_BE_{what}", f"AISHE B.Tech. + B.E. {'enrolment' if what == 'ENROL' else 'out-turn'} (sum)", y,
            tot["BTECH_" + what, y] + tot["BE_" + what, y], "students", f"AISHE Final Report {y} (derived sum)", "Ministry of Education", AURL[y],
            AN + " Derived: B.Tech. + B.E.", status="estimated")

# ---- 4. EPFO payroll by age band, fiscal years -------------------------------------------------------------
UEP = "https://mospi.gov.in/sites/default/files/press_release/Payroll%20Reporting%20in%20India-An%20Employment%20Perspective%20-%20August%2C%202024%20211024.pdf"
EP = {  # fy: band -> (new, ceased, rejoined)
    "FY2017-18 (from Sep-17)": ((1956512, 1057787, 62051), (2273545, 1897129, 182599), (8457404, 7727789, 823325)),
    "FY2018-19": ((3466829, 1652918, 529089), (3639953, 2992679, 1124427), (13944349, 12296941, 4464815)),
    "FY2019-20": ((2946147, 1429927, 1023309), (2872475, 2676071, 2000547), (11040683, 10996914, 7814625)),
    "FY2020-21": ((2309151, 1050990, 886223), (2090123, 2215865, 2229908), (8548898, 9783037, 8942514)),
    "FY2021-22": ((3098062, 1294808, 1151462), (2929491, 2771213, 3259611), (10865063, 11991752, 13361314)),
    "FY2022-23": ((3378853, 1450388, 1297462), (3030667, 3105413, 3699594), (11498453, 13367263, 15720499)),
    "FY2023-24": ((3440358, 1749919, 1548338), (2771403, 3317411, 3835654), (10993119, 14988125, 17143210))}
EN = ("Administrative records of EPF-covered establishments: a flow of formal enrolments, including re-joining and formalisation of existing jobs, "
      "not net job creation. Provisional, continuously revised (vintage 25 Oct 2024). No harmonised international counterpart.")
for fy, bands in EP.items():
    net = [n - c + r for n, c, r in bands]
    new = [b[0] for b in bands]
    for code, nm, nv, wv in [("Y18_21", "age 18-21", net[0], new[0]), ("Y22_25", "age 22-25", net[1], new[1]),
                             ("Y18_25", "age 18-25", net[0] + net[1], new[0] + new[1]), ("ALL", "all ages", net[2], new[2])]:
        add(f"GOI_EPFO_NEW_{code}", f"EPFO new subscribers, {nm}", fy, wv, "persons", "Payroll Reporting in India: An Employment Perspective - August 2024, s.2.1",
            "MoSPI (from EPFO)", UEP, EN)
        add(f"GOI_EPFO_NET_{code}", f"EPFO net payroll additions, {nm}", fy, nv, "persons", "Payroll Reporting in India: An Employment Perspective - August 2024, s.2.1",
            "MoSPI (from EPFO)", UEP, EN + " Net = new - ceased + rejoined, computed from the published table.", status="estimated")
for per, prid, y, a in [("2025-06", 2158341, 972000, 2189000), ("2025-07", 2169975, 913000, 2104000)]:
    for code, nm, x in [("Y18_25", "age 18-25", y), ("ALL", "all ages", a)]:
        add(f"GOI_EPFO_NET_{code}_M", f"EPFO net payroll additions, {nm} (single month)", per, x, "persons", "EPFO provisional payroll release",
            "Ministry of Labour & Employment (PIB)", f"https://www.pib.gov.in/PressReleasePage.aspx?PRID={prid}", EN.replace(" (vintage 25 Oct 2024)", "") + " Rounded in the release (lakh, 2 decimals).")

# ---- 5. RBI survey of software and ITES exports ------------------------------------------------------------
RU = "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid="
RBI = {"FY2016-17": (45700, 97.1, 67.2, 64.1, 3.1, 23.0), "FY2017-18": (48664, 108.4, 74.0, 70.3, 3.7, 26.7), "FY2018-19": (51278, 117.9, 79.8, 76.2, 3.6, 29.3),
       "FY2019-20": (52258, 128.6, 85.7, 80.7, 5.0, 33.3), "FY2020-21": (54338, 133.7, 87.3, 82.8, 4.5, 37.5), "FY2021-22": (56542, 156.7, 106.2, 101.7, 4.5, 42.3),
       "FY2022-23": (58937, 185.5, 124.9, 119.8, 5.1, 51.2), "FY2023-24": (61562, 190.7, 131.0, 125.5, 5.5, 50.1), "FY2024-25": (63625, 204.7, 138.1, 131.3, 6.8, 55.8),
       "FY2025-26": (63625, 221.4, 153.4, 147.0, 6.4, 56.0)}
for fy, (pr, t, c, it, sp, bpo) in RBI.items():
    assert abs(it + sp - c) < 0.15, fy
    for code, nm, x in [("TOTAL", "total software services exports (computer services + ITES/BPO + engineering), excl. overseas commercial presence", t),
                        ("COMPUTER", "computer services exports (IT services + software products)", c), ("IT", "IT services exports", it), ("BPO", "BPO services exports", bpo)]:
        add(f"GOI_RBI_SWEXP_{code}", f"RBI survey: {nm}", fy, x, "USD bn", "Survey on Computer Software and ITES Exports, Table 2", "Reserve Bank of India", f"{RU}{pr}",
            "Fiscal year Apr-Mar; final estimate grossed up from a company survey; latest release carrying the year is used.")

# ---- 6. DPIIT recognised startups --------------------------------------------------------------------------
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
DN = "Jobs are self-reported by startups and not audited. "
ORG = "DPIIT, Ministry of Commerce & Industry (PIB)"
for y, n, j in zip(range(2019, 2024), (10604, 13798, 19371, 26330, 34779), (123071, 151196, 194565, 266461, 390512)):
    add("GOI_DPIIT_STARTUPS_YEAR", "DPIIT-recognised startups, recognised in the year", str(y), n, "entities", "PIB release, Annexure I grand total", ORG, PIB + "2002100", "Calendar year, as on 31 Dec 2023.")
    add("GOI_DPIIT_JOBS_YEAR", "Direct jobs reported by recognised startups, in the year", str(y), j, "jobs", "PIB release, Annexure II grand total", ORG, PIB + "2002100", DN + "Calendar year, as on 31 Dec 2023.")
for y, j in ((2016, 10), (2017, 43322), (2018, 88147)):
    add("GOI_DPIIT_JOBS_YEAR", "Direct jobs reported by recognised startups, in the year", str(y), j, "jobs", "Rajya Sabha Q1189, 16 Dec 2022 (PIB)", ORG, PIB + "1884256",
        DN + "Older vintage (as on 30 Nov 2022); later vintages revise every year upward, so do not chain tightly to 2019-2023.")
for fy, n, j in (("FY2024-25", 36400, 366870), ("FY2025-26", 55200, 499400)):
    add("GOI_DPIIT_STARTUPS_YEAR", "DPIIT-recognised startups, recognised in the year", fy, n, "entities", "PIB release on Startup India FY2025-26, Table 1", ORG, PIB + "2253019", "Fiscal year; published as a floor ('+').")
    add("GOI_DPIIT_JOBS_YEAR", "Direct jobs reported by recognised startups, in the year", fy, j, "jobs", "PIB release on Startup India FY2025-26, Table 1", ORG, PIB + "2253019", DN + "Fiscal year; published as a floor ('+').")
for d, n, j, pr in (("2022-11-30", 84012, 863608, 1884256), ("2023-12-31", 117254, 1242000, 2002100), ("2024-06-30", 140803, 1553000, 2043805),
                    ("2024-12-31", 157706, 1728000, 2098452), ("2026-03-31", 223000, 2336000, 2253019)):
    add("GOI_DPIIT_STARTUPS_CUM", "DPIIT-recognised startups, cumulative", d, n, "entities", "PIB release", ORG, PIB + str(pr), "Cumulative recognitions, including cancelled and expired; not a count of live firms." + (" Rounded floor (2.23 lakh+)." if d > "2026" else ""))
    add("GOI_DPIIT_JOBS_CUM", "Direct jobs reported by recognised startups, cumulative", d, j, "jobs", "PIB release", ORG, PIB + str(pr), DN + ("Exact in source." if d < "2023" else "Rounded in source (lakh)."))

# ---- 7. AICTE: the live dashboard is unreachable, so reuse what the project already holds ------------------
KEEP = {"AICTE_ENGG_DD_INTAKE", "AICTE_ENGG_DD_ENROL", "AICTE_ENGG_DD_PASSED", "AICTE_ENGG_DD_PLACED", "AICTE_BTECH_FILL_RATE", "AICTE_UG_INTAKE_EP", "AICTE_UG_ENROL_EP"}
with open(os.path.join(HERE, "graduate_supply_outcomes.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["series_id"] in KEEP and r["value"].strip():
            r["series_id"] = "GOI_" + r["series_id"]
            r["notes"] = f"basis=GOI_NATIONAL; carried over from graduate_supply_outcomes.csv; {r['notes']}"
            if r["source_grade"] != "A":
                r["notes"] += " AICTE figure as reported by the press; AICTE dashboard could not be reached to confirm."
            rows.append({c: r[c] for c in COLS})
for y, x in (("2012-13", 1549000), ("2014-15", 1705000), ("2021-22", 1253000)):
    add("GOI_AICTE_UG_INTAKE_AF", "AICTE approved intake, UG engineering (degree only)", y, x, "seats", "Technical seats: how many India approves, and how many go empty", "Avanti Fellows (from the AICTE panel)",
        "https://docs.avantifellows.org/analyses/aicte-aishe-capacity/", "Secondary reading of AICTE data, rounded in source (lakh). The same source drops AICTE 2022-23 as an incomplete load and calls 'placed' unusable because it exceeds 'passed' in 2020-21 (273% for UG).", grade="C")

rows.sort(key=lambda r: (r["series_id"], r["period"]))
keys = [(r["series_id"], r["period"]) for r in rows]
assert len(keys) == len(set(keys)), "duplicate series/period: %s" % [k for k in keys if keys.count(k) > 1][:3]
with open(os.path.join(HERE, "official_india_series.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print(f"wrote {len(rows)} rows, {len({r['series_id'] for r in rows})} series")
