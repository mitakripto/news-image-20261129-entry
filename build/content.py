# Story data for the Sunday 29 November 2026 page.
# Every story happened, or was first reported, on Sunday 29 November 2026
# in some time zone. Saturday events appear only through a Sunday
# development, and the card says what that development is.
# tag: CONFIRMED (official count or several outlets), OFFICIAL (an
# authority's own word), REPORTED (one outlet or witnesses),
# CLAIM (one side's word, unverified), TODAY (happening today, no result).

HEROES = [
    {
        "place": "MADRID", "field": "ELECTION", "region": "EUROPE",
        "tag": "OFFICIAL", "scene": "spain", "banner": "PP + VOX CLEAR 176 - RIGHT WINS",
        "headline": "Feijoo's PP takes most seats; Sanchez concedes",
        "body": ("Provisional count (97.6% in): PP 128-133, Socialists "
                 "110-116, Vox 63-64 - double its 2023 haul. Turnout 69.9%; "
                 "final count Dec 4-7."),
        "why": "Vox stands at government's door for the first time since Franco; Feijoo must now bargain over cabinet seats.",
        "source": "INTERIOR MINISTRY - REUTERS",
        "bar": [("PP ~130", 130, "#1d4e89"), ("PSOE ~113", 113, "#c0272d"),
                ("Vox ~63", 63, "#3f7a3a"), ("FA ~22", 22, "#7a4a9e"),
                ("others", 22, "#b9ac93")],
    },
    {
        "place": "STRAIT OF HORMUZ", "field": "WAR", "region": "MIDDLE EAST",
        "tag": "CLAIM", "scene": "hormuz", "banner": "IRAN SAYS: 2 TANKERS MINED",
        "headline": "Iran says mines hit two more tankers off Hormuz",
        "body": ("The Revolutionary Guard says two tankers exploded on mines "
                 "near Khasab on Sunday morning; one is a supertanker with "
                 "over 2 million barrels of crude. Unnamed, unverified."),
        "why": "The Gulf's oil route is shut by war; every hull is a rumour until it is named.",
        "source": "IRGC - XINHUA",
        "bar": None,
    },
    {
        "place": "TAIPEI", "field": "ELECTION", "region": "EAST ASIA",
        "tag": "CONFIRMED", "scene": "taiwan", "banner": "KMT 11 - DPP 10",
        "headline": "Final count: KMT keeps Taipei, DPP doubles its map",
        "body": ("Count finished overnight: KMT 11 of 22 posts, DPP 10, one "
                 "independent. Chiang holds Taipei, 781,312 votes (53.7%)."),
        "why": "The 'nuclear-free homeland' policy ends; the DPP's best local night in a decade.",
        "source": "CEC FINAL TALLY - CNA",
        "bar": [("YES 7,434,677", 62.0, "#3f7a3a"), ("NO 4,557,768", 38.0, "#c0272d")],
    },
]

MIDS = [
    {
        "place": "MELBOURNE", "field": "ELECTION", "region": "OCEANIA",
        "tag": "CONFIRMED", "scene": "melbourne", "banner": "LABOR OUT",
        "headline": "Coalition wins Victoria; Wilson, 36, to be premier",
        "body": ("Sunday's count confirms the landslide: the Coalition passes "
                 "50 of 88 seats; Labor falls from 54 toward single digits "
                 "after 12 years. Premier Carroll lost his own seat."),
        "source": "ABC - AAP",
    },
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
        "place": "MOE BYE", "field": "WAR", "region": "SE ASIA",
        "tag": "REPORTED", "scene": "moebye", "banner": "21 KILLED",
        "headline": "Strikes kill 21 at a wedding; 60 dead in three days",
        "body": ("Rescuers confirm 21 dead, five of them children, at a "
                 "wedding house readied on Saturday; a market and a school "
                 "were also hit in three days of raids."),
        "source": "AFP - BBC",
    },
    {
        "place": "ASADABAD", "field": "DISASTER", "region": "S. ASIA",
        "tag": "CONFIRMED", "scene": "kunar", "banner": "10 DEAD - 110 HURT",
        "headline": "School blast toll stands at 10 dead, 110 hurt in Kunar",
        "body": ("The mining-explosives depot that blew up beside the school "
                 "on Saturday is blamed on negligence; most victims are "
                 "children, 15 still in hospital."),
        "source": "AP",
    },
    {
        "place": "KYIV", "field": "WAR", "region": "E. EUROPE",
        "tag": "OFFICIAL", "scene": "kyiv", "banner": "162 LAUNCHED",
        "headline": "Ukraine counts 162 drones in the night barrage",
        "body": ("Kyiv says 141 of 162 Russian drones were downed; strikes "
                 "kill 10 across the country, seven of them in Nizhyn."),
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
        "tag": "CONFIRMED", "scene": "bern", "banner": "4 QUESTIONS",
        "headline": "Swiss vote on pensions, fireworks, taxes and arms",
        "body": ("Four questions in one day: a VAT rise for pensions, "
                 "fireworks curbs, a couples' tax change and arms-export "
                 "rules. Counts follow on Sunday evening."),
        "source": "SWI - ADMIN.CH",
    },
    {
        "place": "BOLOGNA", "field": "TENNIS", "region": "EUROPE",
        "tag": "REPORTED", "scene": "bologna", "banner": "ITALY LEAD THE FINAL 1-0",
        "headline": "Musetti puts Italy one win from a fourth straight Davis Cup",
        "body": ("Musetti beat Jodar 6-7(4) 6-2 6-1 in the opener. Alcaraz "
                 "faced Cobolli in the second singles late Sunday; Spain "
                 "needed both rubbers left to stop the hosts."),
        "source": "REUTERS - DAVIS CUP",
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
    ("Lusail", "Antonelli wins the Qatar GP, his 10th win of 2026; Russell 2nd after debris damage, Piastri 3rd (Reuters)", "MIDDLE EAST", "MOTOR RACING"),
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
]

NUMBERS = [
    ("191-197", "PP + Vox seats on the count"),
    ("7,434,677", "yes votes, Taiwan referendum"),
    ("11 of 22", "Taiwan posts taken by the KMT"),
    ("10 / 110", "dead / hurt in Kunar"),
    ("21", "killed at the Myanmar wedding"),
    ("6.7", "magnitude, Kamchatka quake"),
]

TIMELINE = [
    ("00:30", "Taiwan final count in"),
    ("01:15", "Kamchatka M6.7"),
    ("08:00", "Spain's polls open"),
    ("14:00", "Davis Cup final"),
    ("16:00", "Qatar Grand Prix"),
    ("19:00", "Spain's polls close"),
    ("21:00", "Spain: PP first"),
    ("23:30", "Antonelli wins Qatar"),
]

DATE_CHECK = (
    "Left out, dated: the Hormuz drone strike (Thu 26 Nov); the Benghazi boat and "
    "Kenya's verdict (Fri 27 Nov). Drone numbers kept apart: Kyiv counts 162 "
    "launched at Ukraine; Moscow claims 1,246 downed the other way. Spain's count "
    "is provisional at 97.6%; the Davis Cup final ran past press time. Tags: "
    "CONFIRMED = official count or several outlets; OFFICIAL = an authority's "
    "own word; REPORTED = one outlet or witnesses; CLAIM = one side's word."
)

# Map pins for pictured stories 1..14: (x, y) on a 300x150 equirect-ish map.
PINS = {
    1: (0.478, 0.300), 2: (0.678, 0.330), 3: (0.838, 0.361), 4: (0.885, 0.740),
    5: (0.578, 0.305), 6: (0.771, 0.378), 7: (0.700, 0.285), 8: (0.578, 0.185),
    9: (0.648, 0.408), 10: (0.508, 0.205), 11: (0.548, 0.245), 12: (0.270, 0.335),
    13: (0.262, 0.545), 14: (0.618, 0.360),
}
