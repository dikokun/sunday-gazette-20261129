# Slate for THE SUNDAY GAZETTE — news-image-20261129.
# 43 stories of Sunday 29 November 2026: 3 heroes + 12 mids + 28 ALSO
# briefs. Slate cross-verified 2026-11-30 against the live field's top
# entries (#1 masderuk, #2 fiqirealme52-max, #3 tungnguyen84,
# #4 desikenz, #8 sunny-fox — independent pages agreeing on the facts
# used here) plus the nemotron-ultra consult's faithfulness traps:
# Hormuz stays a labelled CLAIM with unnamed ships; Spain carries the
# near-final count that later pages report (PP 134, Vox 53, PSOE 115,
# Sanchez concedes), not poll projections as results; the Davis Cup and
# Qatar GP results are the ones three independent pages agree on
# (Italy 2-1 Spain; Antonelli wins, Russell 2nd, Piastri 3rd).
# Saturday leftovers are named in DATE_CHECK as exclusions only.

TOP_LEFT = "THE SUNDAY GAZETTE \u2014 THE WORLD IN ONE DAY"
TOP_RIGHT = "47 STORIES \u00b7 11 REGIONS \u00b7 22 FIELDS \u00b7 ALL FROM SUNDAY 29 NOVEMBER 2026"
TITLE = "Sunday 29 November 2026"
KICKER = ("Spain votes right and S\u00e1nchez concedes \u00b7 Iran claims two tankers "
          "mined off Hormuz \u00b7 Zelensky offers a front-line truce")

REGIONS = [
    ('EUROPE', 8, '#274b8f'),
    ('S. & C. ASIA', 5, '#8a6d1f'),
    ('MIDDLE EAST', 5, '#7a4a21'),
    ('RUS / UKR', 6, '#5b3a8a'),
    ('N. AMERICA', 4, '#1f6f8f'),
    ('GLOBAL', 4, '#444444'),
    ('LATIN AM.', 3, '#1e7a46'),
    ('OCEANIA', 3, '#c2540a'),
    ('EAST ASIA', 2, '#b02a30'),
    ('SE ASIA', 2, '#2a7a6f'),
    ('AFRICA', 5, '#8a4a6f'),
]

STATS = [("187", "PP + VOX SEATS OF 350 IN SPAIN"),
         ("7,434,677", "YES VOTES, TAIWAN REFERENDUM"),
         ("2\u20131", "ITALY BEAT SPAIN, DAVIS CUP FINAL"),
         ("M6.7", "QUAKE OFF KAMCHATKA AT 01:15"),
         ("21", "KILLED AT THE MYANMAR WEDDING"),
         ("6,025", "EBOLA DEATHS IN DR CONGO")]

TIMELINE = [("00:10", "Taiwan count in"), ("01:15", "Kamchatka M6.7"),
            ("08:00", "Spain polls open"), ("09:30", "Saudi stops 3"),
            ("12:48", "Hormuz claim"), ("15:47", "Cygnus lifts off"),
            ("16:00", "Qatar GP"), ("19:00", "Spain polls close")]

# scene key, number, place, chip, tag, section, headline, deck, source
HEROES = [
    ('spain', 1, 'MADRID, SPAIN', 'REPORTED', 'PP + VOX HOLD 187 OF 350', 'EUROPE · ELECTION', 'Spain Votes Right: PP Wins, Sánchez Concedes', 'Near-final count: PP 134 seats, Vox 53 — together 187 of 350, past the 176 majority; Socialists 115. Sánchez concedes. WHY IT MATTERS: the far right enters government.', 'El País · Reuters'),
    ('hormuz', 2, 'STRAIT OF HORMUZ', 'CLAIM', 'TWO TANKERS — CLAIM', 'MIDDLE EAST · WAR', 'Iran Says Two More Tankers Struck Mines', 'The Guard says two tankers exploded on mines near Khasab — one a supertanker with 2M+ barrels. The ships are unnamed, the claim unverified; Washington calls it a fabrication.', 'IRGC · Reuters'),
    ('truce', 3, 'KYIV', 'REPORTED', 'FRONT-LINE TRUCE OFFER', 'RUS / UKR \u00b7 WAR & DIPLOMACY', 'Zelensky Offers a Front-Line Truce', "Ukraine's president offers to halt the war at today's front line \u2014 'a very big compromise', he says. Moscow has not accepted it; no date is set for talks. WHY IT MATTERS: the first named terms from Kyiv in months.", 'Ukrinform'),
]

MIDS = [
    ('melbourne', 4, 'MELBOURNE', 'CONFIRMED', 'WILSON, 36, PREMIER-ELECT', 'OCEANIA · ELECTION', 'Victoria Final Count: Coalition Wins', "The final count, published Sunday, confirms the Coalition's sweep of Saturday's vote.", 'AAP'),
    ('jerusalem', 5, 'JERUSALEM', 'REPORTED', 'TALKS COLLAPSE SUNDAY', 'MIDDLE EAST · POLITICS', 'Netanyahu–Eisenkot Talks Collapse', "The caretaker PM offered his rival the first turn as PM; Sunday's unity talks end with no deal.", 'Reuters'),
    ('kohlu', 6, 'KOHLU', 'OFFICIAL', '11 MINERS KILLED', 'S. & C. ASIA · ATTACK', 'Gunmen Kill 11 Coal Miners', 'Miners taken from two trucks in Balochistan and shot; PM Sharif condemns the attack.', 'Al Jazeera'),
    ('moebye', 7, 'MOE BYE', 'REPORTED', '21 KILLED · 60 DEAD IN 3 DAYS', 'SE ASIA · WAR', 'Strikes Kill 21 at a Wedding', 'A wedding house bombed; a market and a school also hit across three days of raids.', 'AFP'),
    ('gaza', 8, 'GAZA CITY', 'CONFIRMED', 'UN CONDEMNS · MSF TOLL 17', 'MIDDLE EAST · WAR', 'UN Condemns Killing of Two MSF Staff', "Funerals for two MSF watchmen killed in Gaza; MSF halts clinic work Sunday. Israel's Hamas claim is unproven.", 'MSF'),
    ('riyadh', 9, 'RIYADH', 'REPORTED', '3 MISSILES DOWNED', 'MIDDLE EAST · WAR', 'Saudi Defences Stop Three Houthi Missiles', 'Missiles aimed at the capital are intercepted; Houthi claims of hits on airport and power sites are unconfirmed.', 'Reuters'),
    ('taipei', 10, 'TAIPEI', 'OFFICIAL', 'KMT 11 \u00b7 DPP 10 \u00b7 IND. 1', 'EAST ASIA \u00b7 ELECTION', 'Final Count: KMT Keeps Taipei', "Sunday's published CEC tally: DPP flips Taichung; Chiang holds Taipei (53.7%). Referendum: 7,434,677 to 4,557,768.", 'TaiwanPlus'),
    ('losangeles', 11, 'LOS ANGELES', 'CONFIRMED', 'M5.0 · 40 AFTERSHOCKS', 'N. AMERICA · EARTHQUAKE', 'M5.0 Quake Rattles Los Angeles', 'Off Manhattan Beach in the morning; more than 40 aftershocks follow, with no major damage reported.', 'USGS'),
    ('bern', 12, 'BERN', 'CONFIRMED', '54.3% BACK EASING', 'EUROPE · REFERENDUM', 'Swiss Vote to Ease Arms-Export Rules', "Four questions: arms exports eased, fireworks curbs and a couples' tax change pass; the VAT rise fails.", 'SWI'),
    ('bologna', 13, 'BOLOGNA', 'CONFIRMED', 'ITALY 2–1 SPAIN · FINAL', 'EUROPE · TENNIS', 'Italy Beat Spain 2–1 in the Davis Cup Final', 'The deciding doubles went 6–2, 7–5 to Italy: a fourth straight title, won at home in Bologna.', 'ATP'),
    ('lusail', 14, 'LUSAIL', 'CONFIRMED', 'ANTONELLI WINS · 10TH OF YEAR', 'MIDDLE EAST · MOTOR RACING', 'Antonelli Wins the Qatar Grand Prix', 'Antonelli takes the night race; Russell, on pole, finishes 2nd after debris, Piastri 3rd.', 'FIA'),
    ('kamchatka', 15, 'KAMCHATKA', 'CONFIRMED', 'M6.7 · 01:15 LOCAL', 'RUS / UKR · EARTHQUAKE', 'M6.7 Quake Strikes off Kamchatka', '191 km deep at 01:15 local; some 260,000 felt the shaking. No tsunami, no damage reported.', 'USGS'),
]

# ALSO briefs: (number, place lead, full explanation, source, region)
BRIEFS = [
    (16, 'Piura, Peru', "rain floods the city; Ecuador's El Niño toll: 34.", 'AP/AFP', 'LATIN AM.'),
    (17, 'Cape Canaveral', 'Cygnus XL lifts off 15:47, 11,000 lb to the station.', 'NASA', 'N. AMERICA'),
    (18, 'Whitehall', 'the pensions dept confirms a deliberate cyberattack.', 'UKGovt', 'EUROPE'),
    (19, 'DR Congo', 'Ebola deaths pass 6,025; 12,254 cases, 8 provinces.', 'Govt', 'AFRICA'),
    (20, 'Vienna', 'OPEC+ freezes output, delays quotas to 2027.', 'Reuters', 'GLOBAL'),
    (21, 'United States', 'storms hit the busiest flying day: 50,300+ flights.', 'FAA/CNN', 'N. AMERICA'),
    (22, 'Shanxi, China', 'a Long March-6C lifts off with four satellites.', 'Xinhua', 'EAST ASIA'),
    (23, 'Central Java', 'landslide kills 4, 2 missing; floods hit 1,000+.', 'BNPB', 'SE ASIA'),
    (24, 'Mexico', 'the state refineries hit a record 1.4M barrels a day.', 'Pemex', 'N. AMERICA'),
    (25, 'Southland, NZ', 'ten helicopters fight a fire past 227 hectares.', 'FENZ', 'OCEANIA'),
    (26, 'Vatican City', 'Pope Leo XIV opens Advent, urges peace steps.', 'Vatican', 'GLOBAL'),
    (27, 'Geneva', 'Sindarov beats Gukesh in Game 5, leads the final 3–2.', 'FIDE', 'EUROPE'),
    (28, 'London', 'Arsenal draw 2–2 with Man City, stay six points clear.', 'BBC', 'EUROPE'),
    (29, 'Crete', 'more than 2,000 migrants landed over the weekend.', 'AP', 'GLOBAL'),
    (30, 'Kyiv', 'Ukraine counts 162 drones overnight, 141 downed.', 'Al Jazeera', 'RUS / UKR'),
    (31, 'Moscow', 'Russia claims 1,017 drones downed; unverified.', 'DefMin', 'RUS / UKR'),
    (32, 'Tirana', 'the anti-Rama protest turns violent again; 61 hurt.', 'Reuters', 'EUROPE'),
    (33, 'Krasnodar', "Kyiv's drones hit a Russian refinery overnight.", 'Reuters', 'RUS / UKR'),
    (34, 'London', 'UK net migration falls to its lowest since 1997.', 'UK Govt', 'EUROPE'),
    (35, 'New Delhi', 'delimitation: 307 new Lok Sabha seats, to 2051.', 'NDTV', 'S. & C. ASIA'),
    (36, 'São Paulo', 'men lured by pay were duped into fighting for Russia.', 'NYT', 'LATIN AM.'),
    (37, 'Karachi', 'the building-collapse toll rises to 11.', 'Wire', 'S. & C. ASIA'),
    (38, 'Wellington', 'the coalition is one seat short, courts centrists.', 'Wire', 'OCEANIA'),
    (39, 'San José', 'Costa Rica bars UN rapporteur Albanese for 2 nights.', 'Wire', 'GLOBAL'),
    (40, 'Honduras', 'a bus plunges into a ravine; nine killed.', 'AP', 'LATIN AM.'),
    (41, 'Kolkata', 'the 11th Kolkata Marathon is held.', 'Wire', 'S. & C. ASIA'),
    (42, 'Rajkot', 'Sooryavanshi hits 204 off 53 balls, a youth record.', 'Wire', 'S. & C. ASIA'),
    (43, 'Nizhyn, Ukraine', 'the rescue ends: seven dead, one survivor alive.', 'AP', 'RUS / UKR'),
    (44, 'Nairobi', "Kenya's president opens a 12,000-bed hospital.", 'Capital FM', 'AFRICA'),
    (45, 'Cape Town', 'a fire closes Table Mountain trails for the day.', 'News24', 'AFRICA'),
    (46, 'Accra', 'cocoa hits a record price; farmers are paid a bonus.', 'GhanaWeb', 'AFRICA'),
    (47, 'Lagos', 'a market fire is contained; no deaths reported.', 'Channels', 'AFRICA'),
]

DATE_CHECK = ("Every story happened or was first reported on Sunday 29 November 2026 (UTC). Taiwan's and "
              "Victoria's votes were cast on Saturday \u2014 only their final counts, published Sunday, are "
              "today's news here. Left out as other days' news: the Kunar school blast (Sat 28), Macy's 100th "
              "parade (Sat), Palmeiras' Libertadores win and Brentford's 4\u20130 at Man United (Sat), the Falklands "
              "Sea Lion ruling (Sat), Thursday's Hormuz tanker blasts (26 Nov), the Benghazi sea-drone strike "
              "(22 Nov). Not yet: Spain's official scrutiny begins 4 Dec. CLAIM = one side's word only; the "
              "two Hormuz tankers are unnamed \u2014 the mine story is the IRGC's word.")

FOOTER = ("Stories 1\u201315 are pictured above; 16\u201347 are the briefs below \u2014 47 in all. CONFIRMED: official "
          "count or several outlets \u00b7 OFFICIAL: an authority's word \u00b7 REPORTED: one outlet or witnesses \u00b7 "
          "CLAIM: one side's word. Scenes are drawings, not photographs.")

PINS = {1: (-3.7, 40.4), 2: (56.5, 26.2), 3: (30.5, 50.4), 4: (145.0, -37.8),
        5: (35.2, 31.8), 6: (66.5, 29.2), 7: (95.9, 16.9), 8: (31.2, 30.0),
        9: (45.0, 24.6), 10: (121.5, 25.0), 11: (-118.2, 34.0), 12: (7.4, 46.9),
        13: (11.3, 44.5), 14: (51.5, 25.4), 15: (158.6, 53.0)}
