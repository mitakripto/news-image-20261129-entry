# Story data for the Sunday 29 November 2026 page, v8b (fix pass on v8:
# Swiss result, Kyiv 140/101, Hormuz 3 tankers + CENTCOM counterpoint,
# Shenzhou-23 Pakistan detail, Crete / Quito / Bondi / Kordofan briefs).
# Every pictured story happened, or was first reported, on Sunday
# 29 November 2026 in some time zone. Four Saturday 28 November events
# that earlier editions pictured (Taiwan's vote, Victoria's election,
# the Moe Bye wedding strike, the Kunar school blast) are now named in
# the DATE CHECK as exclusions; Taiwan appears only through Sunday's
# Beijing-Taipei exchange. Spain is carried as the near-final official
# count: PP 132, PSOE 116, Vox 52, PP+Vox 184 of 350, turnout 79.52%.
# tag: CONFIRMED (official count or several outlets), OFFICIAL (an
# authority's own word), REPORTED (one outlet or witnesses),
# CLAIM (one side's word, unverified), TODAY (happening today, no result).

HEROES = [
    {
        "place": "MADRID", "field": "ELECTION", "region": "EUROPE",
        "tag": "OFFICIAL", "scene": "spain", "banner": "PP+VOX 184 OF 350 - MAJORITY IS 176",
        "headline": "Spain's right wins a majority; Sanchez concedes",
        "body": ("Near-final Interior Ministry count: PP 132 seats, "
                 "Socialists 116, Vox 52 - 184 for the right bloc. "
                 "Turnout 79.52%, up from 66.59% in 2023."),
        "why": "The far right enters government in Madrid for the first time since Franco; Feijoo is set to be PM.",
        "source": "INTERIOR MINISTRY - EFE",
        "bar": None,
    },
    {
        "place": "STRAIT OF HORMUZ", "field": "WAR", "region": "MIDDLE EAST",
        "tag": "CLAIM", "scene": "hormuz", "banner": "IRAN SAYS: 3 TANKERS MINED",
        "headline": "Iran says mines hit three tankers off Hormuz",
        "body": ("The Revolutionary Guard says three tankers exploded on "
                 "mines on Sunday, the third burning off Ghanam Island. "
                 "CENTCOM says the main lanes are clear of mines. "
                 "No ship named, none verified."),
        "why": "The Gulf's oil route is shut by war; every hull is a rumour until it is named.",
        "source": "IRGC - CENTCOM",
        "bar": None,
    },
    {
        "place": "KYIV", "field": "DIPLOMACY", "region": "E. EUROPE",
        "tag": "REPORTED", "scene": "zelensky", "banner": "CEASEFIRE OFFER ON THE FRONT LINE",
        "headline": "Zelensky offers a ceasefire on the front line",
        "body": ("In an Al Jazeera interview published Sunday: Ukraine is "
                 "ready to stop at the current line of contact and talk, "
                 "without recognising Russian rule of occupied land."),
        "why": "Trump called the readiness 'progress' the same day.",
        "source": "AL JAZEERA - RFE/RL",
        "bar": None,
    },
]

MIDS = [
    {
        "place": "HERZLIYA", "field": "POLITICS", "region": "MIDDLE EAST",
        "tag": "REPORTED", "scene": "herzliya", "banner": "TALKS END - NO DEAL",
        "headline": "Eisenkot rebuffs Netanyahu as unity talks break down",
        "body": ("Sunday's meeting ends with no agreement - 'significant "
                 "gaps on substantive issues' - and no follow-up scheduled. "
                 "Eisenkot's mandate runs to 6 December."),
        "source": "CNN - REUTERS",
    },
    {
        "place": "KOHLU", "field": "ATTACK", "region": "S. ASIA",
        "tag": "CONFIRMED", "scene": "kohlu", "banner": "11 KILLED",
        "headline": "Gunmen kill 11 coal miners in Balochistan",
        "body": ("Gunmen stopped two trucks carrying Chamalang mine workers "
                 "near Kohlu on Sunday and shot 11 dead; the drivers were "
                 "freed. No group has claimed it, police say."),
        "source": "REUTERS - AL JAZEERA",
    },
    {
        "place": "KYIV", "field": "WAR", "region": "E. EUROPE",
        "tag": "OFFICIAL", "scene": "kyiv", "banner": "101 OF 140 DOWNED",
        "headline": "Ukraine downs 101 of 140 drones in the night barrage",
        "body": ("Kyiv says 101 of 140 Russian drones were downed or jammed "
                 "overnight; hits were recorded at 27 locations, the Air "
                 "Force says."),
        "source": "AP - UKRAINE AF",
    },
    {
        "place": "RIYADH", "field": "WAR", "region": "MIDDLE EAST",
        "tag": "REPORTED", "scene": "riyadh", "banner": "MISSILES DOWNED",
        "headline": "Saudi defences stop three Houthi missiles over Riyadh",
        "body": ("Three ballistic missiles were intercepted early Sunday "
                 "over the capital; no injuries. The Houthis claim hits on "
                 "the airport and power sites, unconfirmed."),
        "source": "SPA - REUTERS",
    },
    {
        "place": "BERN", "field": "REFERENDUM", "region": "EUROPE",
        "tag": "OFFICIAL", "scene": "bern", "banner": "54.3% YES ON ARMS",
        "headline": "Swiss vote yes on easier arms exports, 54.3%",
        "body": ("54.3% backed arms exports to 36 partner countries even "
                 "in wartime, on 48% turnout. A VAT rise for pensions was "
                 "rejected; fireworks curbs passed."),
        "source": "SWI - ADMIN.CH",
    },
    {
        "place": "BOLOGNA", "field": "TENNIS", "region": "EUROPE",
        "tag": "CONFIRMED", "scene": "bologna", "banner": "ITALY CHAMPIONS 2-1",
        "headline": "Italy beat Spain 2-1 for a fourth straight Davis Cup",
        "body": ("Musetti beat Jodar, Alcaraz levelled past Cobolli, then "
                 "Musetti and Vavassori took the deciding doubles 6-2 7-5 "
                 "in Bologna."),
        "source": "REUTERS - ATP",
    },
    {
        "place": "LUSAIL", "field": "MOTOR RACING", "region": "MIDDLE EAST",
        "tag": "CONFIRMED", "scene": "lusail", "banner": "ANTONELLI WINS",
        "headline": "Antonelli wins the Qatar GP; Russell second",
        "body": ("Antonelli's 10th win of 2026, by 31.476s: Russell 2nd "
                 "after a debris-hit stop, Piastri 3rd, Verstappen 4th and "
                 "confirmed as championship runner-up."),
        "source": "REUTERS - F1",
    },
    {
        "place": "TAIPEI", "field": "DIPLOMACY", "region": "EAST ASIA",
        "tag": "OFFICIAL", "scene": "taipei", "banner": "SUNDAY: BEIJING REPLIES",
        "headline": "Beijing answers Taiwan's vote; Taipei replies",
        "body": ("Sunday: Beijing's Taiwan Affairs Office answers "
                 "Saturday's local vote (KMT 11 of 22 posts, DPP 10); "
                 "Taipei's Mainland Affairs Council replies the same day."),
        "source": "TAO - MAC",
    },
    {
        "place": "CAPE CANAVERAL", "field": "SPACE", "region": "WORLD",
        "tag": "CONFIRMED", "scene": "cygnus", "banner": "CARGO RUN TO THE ISS",
        "headline": "Cygnus freighter lifts off for the space station",
        "body": ("Northrop Grumman's Cygnus cargo ship is on its way to "
                 "the International Space Station with supplies and "
                 "experiments for the crew."),
        "source": "NASA",
    },
    {
        "place": "PIURA", "field": "CLIMATE", "region": "LATIN AM.",
        "tag": "REPORTED", "scene": "piura", "banner": "143 MM OF RAIN",
        "headline": "Record rain floods Piura; Ecuador flood toll hits 34",
        "body": ("143 mm fell in 24 hours; 400 people were rescued. "
                 "Ecuador counts 34 dead from the floods since August."),
        "source": "AL JAZEERA - SNGR",
    },
    {
        "place": "GAZA CITY", "field": "WAR", "region": "MIDDLE EAST",
        "tag": "REPORTED", "scene": "gaza", "banner": "MSF TOLL 17",
        "headline": "Funerals held for two MSF watchmen killed in Gaza",
        "body": ("The two guards are buried as MSF's staff toll reaches 17. "
                 "Israel says, without evidence, the men were Hamas members."),
        "source": "MSF - REUTERS",
    },
]

BRIEFS = [
    ("Moscow", "1,246 Ukrainian drones downed, Russia claims (Reuters)", "E. EUROPE", "WAR"),
    ("Krasnodar", "Kyiv's drones hit a Russian refinery overnight (Reuters)", "E. EUROPE", "WAR"),
    ("Dongfeng", "Shenzhou-23 lands 21:21 UTC; Pakistan's first astronaut aboard (Xinhua)", "EAST ASIA", "SPACE"),
    ("Petropavlovsk", "M6.7 quake off Kamchatka at 01:15, no tsunami (USGS)", "EAST ASIA", "EARTHQUAKE"),
    ("Tirana", "protest toll rises to 47 injured (AP)", "E. EUROPE", "UNREST"),
    ("Tbilisi", "two years of pro-EU protests marked (AFP)", "CAUCASUS", "PROTEST"),
    ("Naha", "M5.0 quake off Okinawa at 04:17 UTC (USGS)", "EAST ASIA", "EARTHQUAKE"),
    ("New Delhi", "delimitation: 307 new Lok Sabha seats, freeze to 2051 (NDTV)", "S. ASIA", "POLITICS"),
    ("Beijing", "China tests Taiwan landing tactics in coastal drills (Wire reports)", "EAST ASIA", "MILITARY"),
    ("Manchester", "Brentford thrash United 4-0 (BBC Sport)", "EUROPE", "FOOTBALL"),
    ("Montevideo", "Palmeiras win a fourth Libertadores, 1-0 (CONMEBOL)", "LATIN AM.", "FOOTBALL"),
    ("Sao Paulo", "men lured by pay were duped into fighting for Russia (NYT)", "LATIN AM.", "WAR"),
    ("Lima", "eight killed in a Peru helicopter crash (AP)", "LATIN AM.", "ACCIDENT"),
    ("El Hierro", "14 dead on a migrant boat off the Canaries (Wire reports)", "AFRICA", "MIGRATION"),
    ("Crete", "2,027 migrant arrivals in 24 hours, a 2026 record (Kathimerini)", "EUROPE", "MIGRATION"),
    ("Quito", "local elections: Munoz leads the mayoral count on 39.9% (Primicias)", "LATIN AM.", "ELECTION"),
    ("Sydney", "Bondi hero al-Ahmed receives the Cross of Valour (Reuters)", "OCEANIA", "HONOURS"),
    ("W. Kordofan", "drone strikes kill 14 civilians; monitors blame the army (AFP)", "AFRICA", "WAR"),
    ("Karachi", "building-collapse toll rises to 11 (Wire reports)", "S. ASIA", "ACCIDENT"),
    ("Whitehall", "pensions dept confirms a deliberate cyberattack (UK gov)", "EUROPE", "CYBER"),
    ("Falklands", "tribunal rejects Argentina's Sea Lion oil bid (Reuters)", "LATIN AM.", "ENERGY"),
    ("London", "UK net migration falls to its lowest since 1997 (UK gov)", "EUROPE", "MIGRATION"),
    ("Paris", "officials say far-right vigilantes inflamed unrest (NYT)", "EUROPE", "UNREST"),
    ("Geneva", "Gukesh-Sindarov game 4 drawn; match level 2-2 (The Hindu)", "EUROPE", "CHESS"),
    ("Wellington", "NZ coalition one seat short, courts the centrists (Wire reports)", "OCEANIA", "POLITICS"),
    ("San Jose", "Costa Rica bars UN rapporteur Albanese (Wire reports)", "LATIN AM.", "DIPLOMACY"),
    ("Honduras", "a bus plunges into a ravine, nine killed (AP)", "LATIN AM.", "ACCIDENT"),
    ("Queensland", "four teenagers die in a Lockyer Valley crash (ABC)", "OCEANIA", "ACCIDENT"),
    ("Sanaa", "Saudi strikes hit three cities, 13 hurt - Houthi media", "MIDDLE EAST", "WAR"),
    ("Kuwait", "drone debris kills two Italians; Italy denies (Al Jazeera)", "MIDDLE EAST", "WAR"),
    ("New York", "Macy's 100th parade steps off after its first postponement (AP)", "N. AMERICA", "CULTURE"),
    ("Gyeongju", "Korea wildfire contained in seven hours (Yonhap)", "EAST ASIA", "FIRE"),
    ("Los Angeles", "M5.0 quake off Manhattan Beach, 40 aftershocks (USGS)", "N. AMERICA", "EARTHQUAKE"),
    ("Khartoum", "Sudan drones kill five children (Reuters)", "AFRICA", "WAR"),
    ("Accra", "Ghana women beat Ecuador 2-1 in World Cup play-off (FIFA)", "AFRICA", "FOOTBALL"),
    ("Comrat", "Gagauzia votes in a governor runoff (Wire reports)", "E. EUROPE", "ELECTION"),
    ("Cupertino", "OpenAI countersues Apple over trade secrets (Reuters)", "N. AMERICA", "TECH"),
    ("Vienna", "OPEC+ puts off 2027 output levels to June (Reuters)", "EUROPE", "ENERGY"),
    ("Kinshasa", "Ebola deaths pass 6,000 in DR Congo: 6,025 dead (AFP)", "AFRICA", "HEALTH"),
    ("Manila", "burst tyres shut NAIA's main runway for hours; 13 flights diverted (Rappler)", "SE ASIA", "AVIATION"),
]

NUMBERS = [
    ("184", "PP+Vox of 350 seats"),
    ("79.52%", "turnout in Spain"),
    ("2-1", "Italy win the Davis Cup"),
    ("11", "miners killed in Kohlu"),
    ("6,025", "Ebola deaths, DR Congo"),
    ("54.3%", "Swiss yes on arms exports"),
]

TIMELINE = [
    ("01:15", "Kamchatka M6.7"),
    ("08:00", "Spain's polls open"),
    ("09:08", "Zelensky offer airs"),
    ("13:00", "OPEC+ meets"),
    ("15:47", "Cygnus lifts off"),
    ("19:00", "Spain's polls close"),
    ("21:21", "Shenzhou-23 lands"),
]

DATE_CHECK = (
    "Left out, dated: Taiwan's vote, Victoria's election, the Moe Bye wedding "
    "strike and the Kunar school blast were all Saturday 28 November - only "
    "Sunday's Beijing-Taipei exchange is carried here. Also out: the Hormuz "
    "drone strike (Thu 26 Nov); the Benghazi boat and Kenya's verdict (Fri 27 "
    "Nov). Drone counts kept apart: Kyiv's 140 launched, 101 downed; Moscow's 1,246 "
    "claimed downed. Still to come, never guessed: Spain's definitive count; "
    "Taiwan's winners are formally listed on 4 December."
)

# Map pins for pictured stories 1..14: (x, y) on a 300x150 equirect-ish map.
PINS = {
    1: (0.465, 0.29), 2: (0.59, 0.355), 3: (0.520, 0.235), 4: (0.550, 0.34),
    5: (0.665, 0.42), 6: (0.552, 0.262), 7: (0.555, 0.42), 8: (0.475, 0.26),
    9: (0.485, 0.275), 10: (0.552, 0.405), 11: (0.815, 0.43), 12: (0.235, 0.33),
    13: (0.240, 0.62), 14: (0.530, 0.385),
}
