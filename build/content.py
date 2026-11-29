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
        "tag": "REPORTED", "scene": "spain", "banner": "350 SEATS - POLLS TO 20:00",
        "headline": "Spain votes in a snap election the far right may decide",
        "body": ("38.7 million voters choose 350 Congress seats; 176 make a "
                 "majority. Sanchez called the vote on 5 October. Final "
                 "polls: PP 31.5%, Socialists 29%, Vox 18% - together the "
                 "right is projected at 187-195 seats."),
        "why": "A PP-Vox win puts the far right in government for the first time since Franco.",
        "source": "EL PAIS - REUTERS",
        "bar": [("PP 31.5%", 31.5, "#1d4e89"), ("PSOE 29%", 29.0, "#c0272d"),
                ("Vox 18%", 18.0, "#3f7a3a"), ("others", 21.5, "#b9ac93")],
    },
    {
        "place": "STRAIT OF HORMUZ", "field": "WAR", "region": "MIDDLE EAST",
        "tag": "CLAIM", "scene": "hormuz", "banner": "IRAN SAYS: 2 TANKERS MINED",
        "headline": "Iran says mines hit two more tankers off Hormuz",
        "body": ("The Revolutionary Guard says two tankers exploded on mines "
                 "near Khasab on Sunday morning; one is a supertanker with "
                 "over 2 million barrels of crude. The ships are unnamed, the "
                 "claim unverified; a third tanker burned Saturday night."),
        "why": "The Gulf's oil route is shut by war; every hull is a rumour until it is named.",
        "source": "IRGC - XINHUA",
        "bar": None,
    },
    {
        "place": "TAIPEI", "field": "ELECTION", "region": "EAST ASIA",
        "tag": "CONFIRMED", "scene": "taiwan", "banner": "KMT 11 - DPP 10",
        "headline": "Final count: KMT keeps Taipei, DPP doubles its map",
        "body": ("The count finished overnight: KMT 11 of 22 posts, DPP 10 "
                 "(up from five in 2022), one independent. Chiang holds "
                 "Taipei with 781,312 votes (53.7%). The nuclear referendum "
                 "passes, 7,434,677 to 4,557,768."),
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
        "tag": "TODAY", "scene": "bologna", "banner": "FINAL TODAY",
        "headline": "Spain face Italy in today's Davis Cup final",
        "body": ("Alcaraz led Spain past Britain 2-0 in the semi-final; "
                 "hosts Italy chase a fourth straight title in Bologna, "
                 "unbeaten in the cup for 1,172 days."),
        "source": "ATP - DAVIS CUP",
    },
    {
        "place": "KAMCHATKA", "field": "EARTHQUAKE", "region": "EAST ASIA",
        "tag": "CONFIRMED", "scene": "kamchatka", "banner": "M6.7 AT 01:15",
        "headline": "M6.7 quake strikes off Kamchatka in the night",
        "body": ("At 01:15 local time, 191 km deep; about 260,000 people "
                 "felt the shaking. Green alert, no tsunami."),
        "source": "USGS",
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
    ("Lusail", "Russell on Qatar GP pole, race tonight (FIA)", "MIDDLE EAST", "MOTOR RACING"),
    ("Cape Canaveral", "Cygnus cargo ship lifts off for the space station (NASA)", "WORLD", "SPACE"),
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
    ("38.7M", "Spaniards vote today"),
    ("7,434,677", "yes votes, Taiwan referendum"),
    ("11 of 22", "Taiwan posts taken by the KMT"),
    ("10 - 110", "dead and hurt in Kunar"),
    ("21", "killed at the Myanmar wedding"),
    ("6.7", "magnitude, Kamchatka quake"),
]

TIMELINE = [
    ("00:30", "Taiwan final count in"),
    ("01:15", "Kamchatka M6.7"),
    ("04:17", "Okinawa M5.0"),
    ("08:00", "Spain's polls open"),
    ("14:00", "Davis Cup final"),
    ("16:00", "Qatar Grand Prix"),
    ("19:00", "Spain's polls close"),
]

DATE_CHECK = (
    "CONFIRMED: official count or several outlets. OFFICIAL: an authority's own word. "
    "REPORTED: one outlet or witnesses. CLAIM: one side's word, unverified. Left out as "
    "other days' news: Thursday's Hormuz drone strike, Friday's Benghazi boat, Kenya's "
    "verdict. Still to come, never guessed: Spain's result, the Davis Cup, the Qatar GP. "
    "Scenes are drawings, not photographs."
)

# Map pins for pictured stories 1..14: (x, y) on a 300x150 equirect-ish map.
PINS = {
    1: (0.465, 0.29), 2: (0.575, 0.37), 3: (0.815, 0.43), 4: (0.885, 0.82),
    5: (0.550, 0.34), 6: (0.725, 0.48), 7: (0.685, 0.40), 8: (0.525, 0.24),
    9: (0.555, 0.42), 10: (0.475, 0.26), 11: (0.485, 0.275), 12: (0.865, 0.17),
    13: (0.235, 0.67), 14: (0.530, 0.385),
}
