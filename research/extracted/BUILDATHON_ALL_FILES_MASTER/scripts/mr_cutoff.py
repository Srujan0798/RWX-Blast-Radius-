"""Parse the Mech Royale practice leaderboard (transcribed from the live page,
retrieved 2026-11-21 ~06:20 UTC) and compute qualification cutoffs.

Scores transcribed from the page. Featured block = baseline + 8 rows shown
above the alphabetical section. Constraint: placement scores are in [0, 15],
and no team may exceed the global-leaderboard top score (5.58) - this resolves
ambiguous concatenated rows (e.g. 'dogma1' 0.65, not 'dogma' 10.65).
"""
import statistics

baseline = 1.15
featured = [
    ("@GMUNVIS", 1.50), ("1212", 3.81), ("42.3%", 3.29), ("2696", 5.42),
    ("314159265", 4.92), ("404 Competition Not Found", 5.02),
    ("5-hour limit reached", 3.94), ("A-bot LLC", 5.58),
]
alphabetical = [
    ("Aberthree", 1.60), ("Aguar\u00e1Guaz\u00fa", 4.00), ("Antalos", 4.85),
    ("Anthony Teti", 4.50), ("Aristotle and Socrates", 2.98), ("AT", 5.52),
    ("ayogima", 3.85), ("BachMendel", 1.67), ("BackwardsDeployeds", 5.10),
    ("benchmaster", 3.75), ("BERRYBOY", 2.15), ("BingBU", 4.58),
    ("blanc", 2.54), ("Bloom", 1.38), ("bluemoon", 3.31),
    ("Blueprinters", 3.94), ("BOAT-badass_of_all_time", 2.42),
    ("Bob the builder", 2.67), ("Bob_the_builder", 3.06), ("BobBuildIt", 5.27),
    ("Boosters", 1.42), ("Boreas", 2.35), ("BotLARP", 3.46),
    ("botted out", 1.15), ("BTP", 0.96), ("Buildmaxx", 2.94),
    ("CEChamps", 4.27), ("CipherX", 2.65), ("CODESTREAK Official", 4.00),
    ("coffee", 2.96), ("Conquer The World", 2.00), ("consistency", 4.29),
    ("Crab", 3.75), ("crypto-kidz", 0.19), ("Cyber_Ai", 3.92),
    ("Darth_Vader", 2.27), ("DE Raw", 2.90), ("DeepBlue", 3.63),
    ("dogma1", 0.65), ("droptable", 3.75), ("dumb&broke", 3.38),
    ("Eagle Eye", 5.00), ("F0RF31T", 2.79), ("Farmers", 4.77),
    ("Fog of War", 2.94), ("fortnite pirate token", 4.19), ("Fraun", 1.58),
    ("geuuu", 3.42), ("giddygiddyboy", 5.31), ("Gocool", 3.17),
    ("Goldor", 3.94), ("Goonies", 3.69), ("Goth and friends", 0.83),
    ("Gradient Zero", 4.06), ("GT Goats", 4.10), ("Hachimi", 4.92),
    ("Hackermen", 3.46), ("Hacktoolz", 2.75), ("Han Solo", 1.48),
    ("HASOAWY", 2.54), ("Hefner", 4.38), ("Hidden Test Cases", 4.96),
    ("hillclimbers", 2.71), ("Hishu", 4.15), ("Hokie404", 3.85),
    ("Huskies", 4.73), ("Huss Huss Husss", 5.23),
    ("I wish I was admitted by Cambridge", 4.35), ("ICT", 1.44),
    ("ImagineLosing", 5.04), ("Infinite Loop", 2.60), ("JojoBizarreUTS", 3.60),
    ("Kanyaraasi", 5.19), ("kpfarn", 0.42), ("kyoto-max", 5.25),
    ("Larp", 1.65), ("Larpers", 3.81), ("Leader_Of_The_Youth", 2.10),
    ("Lebron3-1", 2.04), ("LogiCat", 2.08), ("Lone Wolf Labs", 2.25),
    ("LSU_i_Bosna_Najbolja", 3.77), ("Mahalas", 5.15), ("ManiFest", 4.10),
    ("martin-brooke", 3.65), ("matchaluvrs394", 4.54), ("MECHX", 4.08),
    ("Meow Meow", 3.00), ("Miles of Smiles", 1.15), ("minicAr", 3.42),
    ("Monked", 3.06), ("Mustikas", 4.75), ("MVai", 0.71), ("N4n0byt3", 4.90),
    ("NecritsSoup", 0.71), ("NeuroForge", 2.67), ("No Code @ City", 3.79),
    ("not even close", 5.02), ("nothingtoseehere", 4.46), ("Nous Duo", 2.98),
    ("Oblivion", 4.13), ("Offset", 2.98), ("oneteam", 4.15), ("Osca", 4.23),
    ("Overcooked", 3.04), ("potato", 3.85), ("potatobug", 4.08),
    ("poteto", 4.96), ("Pro", 2.79), ("prompt-gods", 4.13), ("QLS", 1.90),
    ("r1ver", 5.10), ("Ranch Relisher", 4.75), ("Renk", 4.10),
    ("RN SUS", 4.96), ("SaturdayNightLive", 4.04), ("scorpion", 5.58),
    ("Shashkito", 3.44), ("sleeper", 4.40), ("Sluggington", 4.00),
    ("Solo dodo", 4.48), ("sonion", 5.00), ("SophiaOmri", 3.67),
    ("STARLIGHT", 2.58), ("Submicro", 2.25), ("Sunny", 1.52),
    ("Suvi Achu", 0.88), ("Tark305", 4.31), ("Team A", 3.44),
    ("Team Elektros", 4.65), ("Team Inventors", 4.67), ("Team O(1)", 3.08),
    ("Team of Cat", 3.65), ("Team-Xero", 3.94), ("The Builder", 1.90),
    ("theGoats", 1.17), ("TigerBuild", 4.04), ("tigerbyte", 5.33),
    ("TigerTown27", 5.42), ("today is yesterday's tomorrow", 4.33),
    ("Tyke", 4.50), ("UMICH IBE", 2.92), ("UNCC TRC", 4.33),
    ("Unlimited PTO", 4.42), ("unos", 3.71), ("Urban-Ers", 3.98),
    ("V.exe", 3.92), ("veinyhardisks", 1.77), ("verityams", 4.31),
    ("Vice City Vibecoders", 2.60), ("vvv(x23)", 3.67), ("Warrior_raviM", 1.17),
    ("We Asked ChatGPT", 4.25), ("who dey", 3.52), ("whyMiso", 4.56),
    ("Wildcat Warrior", 1.56), ("WolfieHacks", 4.48), ("Wolverines", 5.21),
    ("WuWuWaWaWuWa", 0.27), ("yoookay", 2.94),
]

teams = featured + alphabetical
scores = sorted((s for _, s in teams), reverse=True)
n = len(teams)
print(f"Transcribed teams (excl. baseline): {n} (page shows 168 teams)")
print(f"Baseline (starter bot): {baseline}")
print(f"Max score: {max(scores)}  Mean: {statistics.mean(scores):.2f}  Median: {statistics.median(scores):.2f}")
for k in (1, 5, 10, 16, 20, 32, 40):
    print(f"Cutoff for top {k:2d}: {scores[k-1]:.2f}")
print(f"Teams >= 4.67 (est. top-32 bar): {sum(1 for s in scores if s >= 4.67)}")
print(f"Teams >= 5.04 (est. top-16 bar): {sum(1 for s in scores if s >= 5.04)}")
print(f"Teams >= baseline 1.15: {sum(1 for s in scores if s >= baseline)}")
# implied mean placement for key scores (place = 16 - score)
for label, s in (("leader 5.58", 5.58), ("top-32 bar ~4.67", 4.67), ("baseline 1.15", 1.15)):
    print(f"{label}: implied mean place = {16 - s:.2f} of 16")
