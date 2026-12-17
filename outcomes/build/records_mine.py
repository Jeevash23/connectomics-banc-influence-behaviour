# Records extracted directly by the blind extractor (Braun2024, Cande2018, Namiki2022, further-search sources).
# Columns follow EXTRACTION.md section 3.
COLS = ["source","dn_name","line","n_dn_types","method","prep","control","behaviour_text","class","role",
        "where","access","headless","notes"]

R = []
def rec(**k):
    d = {c: "" for c in COLS}
    d.update(k)
    R.append(d)

# ---------------- Braun2024 (Nature 630:686) ----------------
B = dict(source="Braun2024", method="CsChrimson", prep="ball", control="no_gal4", access="full_text")
bn = "Control: wild-type (Phinney Ridge or Canton S) crossed to UAS-CsChrimson (no DN driver). Spherical treadmill, laser on neck/thorax."
rec(**B, dn_name="MDN", line="SS03131", n_dn_types="1", behaviour_text="backwards walking",
    **{"class":"all_legs"}, role="main", where="Fig. 2a; Fig. 4d; Extended Data Fig. 1d,e", headless="persisted",
    notes=bn+" Headless vs intact backward probability P=0.265 (Supp. Table 5).")
rec(**B, dn_name="DNp09", line="SS01540", n_dn_types="1", behaviour_text="forwards walking",
    **{"class":"all_legs"}, role="main", where="Fig. 2a; Fig. 4b; Extended Data Fig. 1d", headless="lost",
    notes=bn+" Heterozygous CsChrimson; headless vs intact forward velocity P=0.006.")
rec(**B, dn_name="DNp09", line="SS01540", n_dn_types="1", behaviour_text="abdominal contraction in intact and headless animals",
    **{"class":"abdomen"}, role="secondary", where="Fig. 4f", headless="persisted",
    notes=bn+" Headless DNp09 vs headless control P=0.006.")
rec(**B, dn_name="DNp09", line="SS01540", n_dn_types="1", behaviour_text="occasional stopping; mostly freezing with homozygous CsChrimson expression",
    **{"class":"still"}, role="secondary", where="Methods, 'Limitations of selected spGAL4 driver lines'", headless="",
    notes=bn+" Homozygous animals not used for the main data.")
rec(**B, dn_name="aDN2", line="aDN2-spGAL4 (R76F12-AD; R18C11-DBD)", n_dn_types="1", behaviour_text="anterior (antennal) grooming at 41.6 uW; resting at 21 uW",
    **{"class":"front_legs"}, role="main", where="Fig. 2a; Fig. 4c,g; Extended Data Fig. 1d", headless="lost",
    notes=bn+" Line also labels non-DN neurons (brain pair, anterior VNC). Grooming probability intact vs headless P=0.006; front-leg approach persisted headless (Fig. 4g).")
rec(**B, dn_name="aDN1", line="aDN1-spGAL4 (18C11-p65AD; R71D01-DBD)", n_dn_types="1", behaviour_text="triggers grooming in intact animals",
    **{"class":"front_legs"}, role="main", where="Extended Data Fig. 5b", headless="lost",
    notes=bn+" Headless: mostly uncoordinated front-leg movements; front-leg approach similar intact vs headless.")
rec(**B, dn_name="DNa01", line="SS00731", n_dn_types="1", behaviour_text="in place turning",
    **{"class":"all_legs"}, role="main", where="Extended Data Fig. 5c", headless="lost", notes=bn)
rec(**B, dn_name="DNa02", line="SS00730", n_dn_types="1", behaviour_text="weakly triggers turning",
    **{"class":"all_legs"}, role="main", where="Extended Data Fig. 5e", headless="lost",
    notes=bn+" Source describes the turning as weak; it is the line's only intact behaviour.")
rec(**B, dn_name="DNb02", line="SS01600", n_dn_types="1", behaviour_text="weakly triggers turning",
    **{"class":"all_legs"}, role="main", where="Fig. 5f; Extended Data Fig. 5d", headless="lost",
    notes=bn+" Source describes the turning as weak; it is the line's only intact behaviour.")
rec(source="Braun2024", method="CsChrimson", prep="headless", control="no_gal4", access="full_text",
    dn_name="DNb02", line="SS01600", n_dn_types="1", behaviour_text="flexion of the front legs in headless animals",
    **{"class":"front_legs"}, role="secondary", where="Extended Data Fig. 5d", headless="",
    notes=bn+" Seen only after decapitation; headless DNb02 vs headless control forward velocity P=0.313.")
rec(**B, dn_name="DNp42", line="SS57807", n_dn_types="1", behaviour_text="triggers backing up in intact animals",
    **{"class":"all_legs"}, role="main", where="Extended Data Fig. 5a", headless="lost", notes=bn)
rec(**B, dn_name="oviDN", line="SS46540", n_dn_types="1", behaviour_text="curling of the abdomen in intact and headless animals",
    **{"class":"abdomen"}, role="main", where="Extended Data Fig. 6a", headless="persisted",
    notes=bn+" Headless oviDN vs headless control P=0.040.")
rec(**B, dn_name="DNg11", line="SS01550", n_dn_types="1", behaviour_text="foreleg rubbing",
    **{"class":"front_legs"}, role="main", where="Extended Data Fig. 6b", headless="persisted",
    notes=bn+" Headless DNg11 vs headless control P=0.014.")
rec(**B, dn_name="Mute", line="SS42606", n_dn_types="1", behaviour_text="ovipositor extension in intact and headless animals",
    **{"class":"abdomen"}, role="main", where="Extended Data Fig. 6c", headless="persisted",
    notes=bn+" Text states persistence; headless Mute vs headless control P=0.117 (n=3/5).")
rec(**B, dn_name="DNg14", line="SS04158", n_dn_types="1", behaviour_text="abdominal dipping and vibration in intact and headless animals",
    **{"class":"abdomen"}, role="main", where="Fig. 5g; Extended Data Fig. 6d", headless="persisted",
    notes=bn+" Headless DNg14 vs headless control P=0.003.")
for dn, ln in [("Web","SS41434"),("DNp24","SS01046"),("DNg30","SS02378"),("DNb01","SS02383"),("DNg16","SS01543")]:
    rec(**B, dn_name=dn, line=ln, n_dn_types="1", behaviour_text="no known intact phenotype and no clear headless phenotype; excluded",
        **{"class":"none"}, role="main", where="Methods, 'Identifying DNs to test predictions'", headless="",
        notes=bn+" Wings removed in this paradigm." + (" Source notes DNb01 is involved in flight saccades elsewhere." if dn=="DNb01" else ""))

# ---------------- Cande2018 (eLife 7:e34275) ----------------
# One record per Figure 6B panel (type-level estimate, averaged over N lines where shown).
C = dict(source="Cande2018", method="CsChrimson", prep="free", control="no_retinal", access="full_text")
group_class = {"Fast Locomotion":"all_legs","Anterior Movements":"front_legs","Slow Locomotion":"all_legs",
               "Slow/Still":"still","Broad Locomotion":"all_legs","Anterior Groom":"front_legs",
               "Wing & Abdomen Movements":"wing_abdomen"}
def dn(code):
    if code == "pIP10": return "pIP10"
    return "DN" + code[0].lower() + code[1:].zfill(2)
# (panel label, N lines or None for single line, group, red-pixel count from Fig. 6B)
panels = [
 ("A4,A10",None,"Fast Locomotion",90),("A5",None,"Fast Locomotion",780),("A7",4,"Fast Locomotion",95),
 ("A8",None,"Fast Locomotion",283),("B5",None,"Fast Locomotion",197),("B6",None,"Fast Locomotion",342),
 ("C2",None,"Fast Locomotion",795),("G7",5,"Fast Locomotion",0),("G9",None,"Fast Locomotion",359),
 ("G16",None,"Fast Locomotion",422),("G25",None,"Fast Locomotion",23),("G27",None,"Fast Locomotion",0),
 ("P1",3,"Fast Locomotion",297),("P2,P11",2,"Fast Locomotion",408),("P5",None,"Fast Locomotion",322),
 ("P7,P13",None,"Fast Locomotion",84),("P16",None,"Fast Locomotion",892),("P17",None,"Fast Locomotion",14),
 ("P18",None,"Fast Locomotion",983),
 ("G1",4,"Anterior Movements",70),("G10",3,"Anterior Movements",1000),("G13",2,"Anterior Movements",570),
 ("G17",2,"Anterior Movements",204),("G26",4,"Anterior Movements",736),("P3",5,"Anterior Movements",32),
 ("P6",2,"Anterior Movements",29),("P7",2,"Anterior Movements",296),("P15",None,"Anterior Movements",138),
 ("P20",3,"Anterior Movements",227),
 ("A5,A7",2,"Slow Locomotion",47),("B2",3,"Slow Locomotion",740),("D2,D3",3,"Slow Locomotion",292),
 ("G3",4,"Slow Locomotion",59),("G15",None,"Slow Locomotion",0),
 ("B1",2,"Slow/Still",718),("D2",2,"Slow/Still",20),("P2",2,"Slow/Still",265),("P9",None,"Slow/Still",1470),
 ("A1",None,"Broad Locomotion",1618),("A2",None,"Broad Locomotion",1488),("B3",2,"Broad Locomotion",603),
 ("P4",4,"Broad Locomotion",570),("P26",None,"Broad Locomotion",1291),("P28",3,"Broad Locomotion",21),
 ("G7,G8",None,"Anterior Groom",1195),("G12",2,"Anterior Groom",454),
 ("G2",7,"Wing & Abdomen Movements",109),("G11",5,"Wing & Abdomen Movements",339),
 ("G30",6,"Wing & Abdomen Movements",655),("P10",4,"Wing & Abdomen Movements",558),
 ("P27",2,"Wing & Abdomen Movements",6),("P29",None,"Wing & Abdomen Movements",961),
 ("pIP10",None,"Wing & Abdomen Movements",1067),
]
named_lines = {"G25":"SS01602","G7,G8":"SS02635","P9":"SS01540"}
text_named = {  # types whose behaviour the text or Figs 2 and 4 name explicitly
 "G25":"transient fast running (Fig. 2D-F)",
 "G7,G8":"head grooming (Fig. 2A-C)",
 "G12":"head grooming (text)",
 "P29":"abdomen grooming (text); the one DN that 'drove abdomen stroking'",
 "P10":"anterior reaching and wing flicking with similar timing (Fig. 4D, line SS01049)",
 "P9":"ran and then paused (freezing) repeatedly (Fig. 4B, line SS01540)",
 "B1":"anterior twitch of the front legs, then froze (Fig. 4C, line SS02542)",
 "P1":"fast running; the jump was too fast to detect, only post-landing running seen (Discussion)",
 "A1":"global increase in locomotor activity (text)","A2":"global increase in locomotor activity (text)",
 "P26":"global increase in locomotor activity (text)",
 "G10":"anterior reaching movements (text)","G13":"anterior reaching movements (text)",
}
for code, n, grp, red in panels:
    names = [dn(c) for c in code.split(",")]
    multi = len(names) > 1
    cls = group_class[grp]
    faint = red < 50 and code not in text_named
    btxt = {"Fast Locomotion":"fast locomotion","Anterior Movements":"anterior movements of the front legs",
            "Slow Locomotion":"slow locomotion","Slow/Still":"slow or still","Broad Locomotion":"broad locomotion",
            "Anterior Groom":"anterior grooming","Wing & Abdomen Movements":"wing and abdomen movements"}[grp]
    if code == "P29": btxt = "abdomen grooming (wing and abdomen movements panel)"
    if code == "P10": btxt = "wing flicking with anterior reaching (wing and abdomen movements panel)"
    if code == "G12": btxt = "head grooming"
    if code == "G25": btxt = "transient fast running"
    if code == "P1":  btxt = "fast running after an undetected jump"
    if code == "P9":  btxt = "running then pausing (freezing); slow/still panel"
    if code == "B1":  btxt = "front-leg twitch then freezing; slow/still panel"
    line = (f"Fig. 6B average of {n} lines" if n else "Fig. 6B single line")
    if code in named_lines: line += f" ({named_lines[code]})"
    note = f"Fig. 6B group '{grp}'; panel red-pixel count {red} (rule: <50 and not named in text = too faint to call)."
    if code in text_named: note += " Text/Figs 2,4: " + text_named[code] + "."
    if multi: note += " Panel covers two DN types."
    if code == "pIP10": note += " Text names no specific behaviour for pIP10 (cited as previously published)."
    if code == "P1": note += " Recorded as the figure group (fast locomotion)."
    rec(**C, dn_name=",".join(names), line=line, n_dn_types=(">1" if multi else "1"),
        behaviour_text=("uncertain: panel too faint to call" if faint else btxt),
        **{"class":("uncertain" if faint else cls)}, role="main", where="Fig. 6B" + ("; Fig. 2" if code in ("G25","G7,G8") else "") + ("; Fig. 4" if code in ("P9","B1","P10") else ""),
        headless="", notes=note)
# secondary behaviours named in the text for Cande types
rec(**C, dn_name="DNp09", line="SS01540", n_dn_types="1", behaviour_text="running before each pause",
    **{"class":"all_legs"}, role="secondary", where="Fig. 4B", headless="", notes="Running followed by freezing, repeated through stimulation.")
rec(**C, dn_name="DNb01", line="SS02542", n_dn_types="1", behaviour_text="anteriorly directed twitch of the front legs at light on and off",
    **{"class":"front_legs"}, role="secondary", where="Fig. 4C; Fig. 5C", headless="", notes="Then froze for most of the stimulation.")
rec(**C, dn_name="DNp10", line="SS01049", n_dn_types="1", behaviour_text="anterior reaching movements",
    **{"class":"front_legs"}, role="secondary", where="Fig. 4D", headless="", notes="Simultaneous with wing flicking.")

# ---------------- Namiki2022 (Curr Biol 32:1189) ----------------
N = dict(source="Namiki2022", method="CsChrimson", prep="flight", control="empty_split", access="full_text")
nn = "Tethered flight, 100 ms 617 nm pulses; control empty split SS03500. Females."
ranked = [ # (rank, cells targeted per Table S1, line)
 (1,"DNg07","SS01074"),(2,"DNg28","SS01063"),(3,"DNp16","SS00735"),(4,"DNp09","SS01540"),(5,"DNp25","SS01052"),
 (6,"DNg26","SS01558"),(7,"DNg15","SS02377"),(8,"DNa04,DNa10","SS02384"),(9,"DNp02","SS01053"),(10,"DNb06","SS02631"),
 (11,"DNa05","SS02536"),(12,"DNg14","SS01069"),(13,"DNb01","SS02542"),(14,"DNa05,DNa07","SS01546"),(15,"DNp18","SS02392"),
 (16,"DNg29","SS01075"),(17,"DNp28","SS01056"),(18,"DNp15","SS01556"),(19,"DNa08","SS02393"),(20,"DNg12","SS02608"),
 (21,"DNg09","SS01058"),(22,"DNb01","SS02383"),(23,"DNb03","SS02552"),(24,"DNp02,DNp11","SS02379"),(25,"DNg07,DNg08","SS02635"),
 # rank 26 = empty control SS03500
 (27,"DNg10","SS02111"),(28,"DNb02","SS02396"),(29,"DNg11","SS01579"),(30,"DNg02","SS02634"),(31,"DNg11","SS02617"),
 (32,"DNg26","SS01061"),(33,"DNg07","SS02551"),(34,"DNp17","SS02553"),(35,"DNg02","SS02627"),(36,"DNp10","SS01049"),
 (37,"DNa07","SS01541"),(38,"DNg02","SS01577"),(39,"DNg02","SS01578"),(40,"DNa07","SS01560"),(41,"DNg02","SS02535"),
 (42,"DNg17","SS02279"),(43,"DNg02","SS01073"),(44,"DNg02","SS02625"),(45,"DNg02","SS01563"),(46,"DNg02","SS02630"),
 (47,"DNg02","SS02550"),(48,"DNg02","SS01562"),(49,"DNg02,DNg03 (+DNg07,DNg08,DNg09)","R42B02"),(50,"DNg02","SS02624"),
]
for rank, cells, line in ranked:
    multi = "," in cells
    base = dict(**N, dn_name=cells, line=line, n_dn_types=(">1" if multi else "1"), where="Fig. 1D,E; Table S1")
    if rank >= 38:
        rec(**base, behaviour_text="large increase in wingbeat amplitude", **{"class":"wings"}, role="main", headless="",
            notes=nn+f" Rank {rank}/50 in Fig. 1E; among the 13 lines with the largest change (text).")
    elif rank == 1:
        rec(**base, behaviour_text="consistent decrease in wingbeat amplitude", **{"class":"wings"}, role="main", headless="",
            notes=nn+" Rank 1/50; text and Fig. 1D single this line out.")
    elif cells == "DNg02":
        rec(**base, behaviour_text="small increase in wingbeat amplitude, scaling with DNg02 cell number", **{"class":"wings"},
            role="weak", headless="", notes=nn+f" Rank {rank}/50; part of the DNg02 cell-number relationship (Figs 1D, 3A,B).")
    elif rank == 16:
        rec(**base, behaviour_text="no detectable change in wingbeat amplitude", **{"class":"none"}, role="main", headless="",
            notes=nn+" Named in text and Fig. 1D as eliciting no detectable change.")
    elif rank < 26:
        rec(**base, behaviour_text="no detectable change in wingbeat amplitude", **{"class":"none"}, role="main", headless="",
            notes=nn+f" Rank {rank}/50, at or below the empty-split control (rank 26); text: most lines elicited no detectable change.")
    else:
        rec(**base, behaviour_text="uncertain: small median change, no per-line test reported", **{"class":"uncertain"}, role="main", headless="",
            notes=nn+f" Rank {rank}/50, above the empty-split control but outside the 13 largest; status not stated by the source.")

# ---------------- Further-search sources ----------------
# Wang2020b: Wang F, Wang K, Forknall N, Parekh R, Dickson BJ. Curr Biol 30:3749-3760 (2020). Full text read in browser (cell.com, open archive).
W = dict(source="Wang2020b", method="Chrimson", access="full_text")
for ln, tag in [("SS61089","DNp13-SS1"),("SS61090","DNp13-SS2")]:
    rec(**W, dn_name="DNp13", line=f"{ln} ({tag})", n_dn_types="1", prep="ball", control="unknown",
        behaviour_text="photoactivation induces ovipositor extrusion in isolated virgin females", **{"class":"abdomen"},
        role="main", where="Fig. 2B,C; Video S2", headless="",
        notes="Video S2 shows females glued ventral side up; preparation for Fig. 2C ('isolated virgin females') not confirmed, so recorded as restrained. Control for Fig. 2C in Table S1 (not read).")
rec(**W, dn_name="DNp13", line="SS61090 (DNp13-SS2)", n_dn_types="1", prep="free", control="no_gal4",
    behaviour_text="continuously extended ovipositors during light ON; never vaginal plate opening", **{"class":"abdomen"},
    role="main", where="Fig. 3A,B", headless="", notes="Virgin females paired with naive males, 30 s ON/OFF; control +/UAS-Chrimson females unchanged (Fig. 3B).")
rec(**W, dn_name="DNp13", line="DNp13 split-GAL4 lines from Namiki et al. 2018 (IDs not given)", n_dn_types="1", prep="ball", control="unknown",
    behaviour_text="they too elicited ovipositor extrusion", **{"class":"abdomen"}, role="main", where="Results, text after Fig. 2",
    headless="", notes="Line IDs and preparation not stated; same assay as Fig. 2 assumed.")

# Wang2021: Wang K, Wang F, Forknall N, ... Dickson BJ. Nature 589:577-581 (2021); read as bioRxiv preprint 10.1101/2020.08.07.241919 (full text).
rec(source="Wang2021", dn_name="vpoDN", line="vpoDN-SS1, -SS2, -SS3 (Extended Data Fig. 1a)", n_dn_types="1", method="Chrimson",
    prep="free", control="unknown", behaviour_text="photoactivation reliably triggered vaginal plate opening (VPO) in isolated females",
    **{"class":"abdomen"}, role="main", where="Fig. 1c,d; Video 2; Fig. 5b (preprint)", access="full_text", headless="",
    notes="Read via bioRxiv preprint; journal version not accessible. Lines described as targeting one pair of female-specific DNs. Classed abdomen: VPO is a movement of the ovipositor (vaginal) plates.")

# Steinfath2025: Steinfath E, Khalili A, ... Clemens J. Nat Commun (2025) 10.1038/s41467-025-64907-9. Full text (PMC12559195).
S = dict(source="Steinfath2025", method="CsChrimson", prep="free", access="full_text")
rec(**S, dn_name="DNp28", line="SS01587 (R11H10-p65.AD; VT033947-GAL4.DBD)", n_dn_types="1", control="no_gal4;no_retinal",
    behaviour_text="inducing female walking; activation accelerates the courted female", **{"class":"all_legs"}, role="main",
    where="Fig. 3C,D", headless="", notes="Females courted by wild-type males; controls DNp28-Gal4 only, UAS-Chrimson only, and no-retinal.")
rec(**S, dn_name="pIP10", line="VT40556-GAL4 / fru-FLP; UAS(FRT.STOP)CsChrimson", n_dn_types="1", control="unknown",
    behaviour_text="drove song but no vibrations", **{"class":"wings"}, role="main", where="Fig. 4B", headless="",
    notes="Solitary males, several light intensities; 'three controls' not specified in text read.")
rec(**S, dn_name="pMP2", line="VT026873-p65.AD; VT028160-GAL4.DBD", n_dn_types="1", control="unknown",
    behaviour_text="drove song but no vibrations", **{"class":"wings"}, role="main", where="Fig. 4B", headless="",
    notes="Solitary males; controls not specified in text read.")

# Shiozaki2024: Shiozaki HM, Wang K, Lillvis JL, ... Stern DL. Nat Neurosci (2024) 10.1038/s41593-024-01738-9. Full text (PMC11452343).
SH = dict(source="Shiozaki2024", dn_name="pIP10", method="CsChrimson", access="full_text")
rec(**SH, line="pIP10 split-LexA (new line, 'cleanly labels pIP10')", n_dn_types="1", prep="free", control="unknown",
    behaviour_text="induced some pulse song and almost no sine song", **{"class":"wings"}, role="main",
    where="Fig. 2b; Extended Data Fig. 4b,d", headless="", notes="Freely moving solitary males.")
rec(**SH, line="pIP10 split-GAL4 (refs 17, 24)", n_dn_types="1", prep="free", control="unknown",
    behaviour_text="drove high levels of pulse song and some sine song", **{"class":"wings"}, role="main",
    where="Extended Data Fig. 4c,d", headless="", notes="Freely moving solitary males.")
rec(**SH, line="pIP10 driver (decapitation control)", n_dn_types="1", prep="headless", control="unknown",
    behaviour_text="elicited song in decapitated flies", **{"class":"wings"}, role="main",
    where="Extended Data Fig. 1q,r", headless="persisted", notes="Used as a control for decapitation damage.")

# Roemschied2023: Roemschied FA, Pacheco DA, ... Murthy M. Nature 622:794 (2023) 10.1038/s41586-023-06632-1. Full text (PMC10600009).
RO = dict(source="Roemschied2023", dn_name="pIP10", line="pIP10 > CsChrimson (VT40556-based; genotype in Supp. Table 2, not read)", n_dn_types="1",
          method="CsChrimson", control="unknown", access="full_text")
rec(**RO, prep="free", behaviour_text="drove stimulus-locked pulse song in solitary males", **{"class":"wings"}, role="main",
    where="Fig. 2b,c; Extended Data Fig. 3", headless="", notes="Strong stimuli sometimes followed by rebound sine song.")
rec(**RO, prep="headless", behaviour_text="song in decapitated solitary males", **{"class":"wings"}, role="main",
    where="Fig. 2e,f,g", headless="persisted", notes="")

# Gaitanidis2025: Gaitanidis A, Pampanin V, ... Consoulas C, Duch C. PLoS Biol (2025) 10.1371/journal.pbio.3003553. Full text (PMC12707685).
rec(source="Gaitanidis2025", dn_name="giant fibre (GF)", line="GF split-GAL4 (R17A04-p65.AD; R68A06-GAL4.DBD)", n_dn_types="1",
    method="CsChrimson", prep="free", control="unknown", behaviour_text="50 ms red flash elicits escape responses with >=80% probability",
    **{"class":"takeoff"}, role="main", where="Fig. 4A,B", access="full_text", headless="",
    notes="Control: same GF driver with UAS-GFP instead of CsChrimson (no response). Prep not stated in text read; escape assay on untethered flies assumed.")

# Li2024: Li M, Chen DS, ... Ding Y. Nat Commun 15:9234? (2024) 10.1038/s41467-024-53610-w. Full text (PMC11519493).
rec(source="Li2024", dn_name="vpoDN,DNp13", line="dsx-GAL4 ∩ Otd-Flp (brain dsx neurons); decapitated", n_dn_types=">1",
    method="CsChrimson", prep="headless", control="unknown", behaviour_text="abdomen extension in decapitated D. melanogaster females",
    **{"class":"abdomen"}, role="main", where="Fig. 4f-i", access="full_text", headless="persisted",
    notes="Only vpoDN and DNp13 project to the VNC in this intersection; intact flies also express it in many brain dsx neurons.")
