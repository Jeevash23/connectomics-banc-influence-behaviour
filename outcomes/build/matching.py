# Unit names and BANC matching (EXTRACTION.md section 6).
# MATCH[unit] = (banc_types joined by ';', match_method, match_confidence)

UNIT_ALIAS = {
    "giant fibre (GF)": "DNp01", "giant fibre": "DNp01", "giant fiber": "DNp01", "GF": "DNp01",
    "P9": "DNp09", "Moonwalker": "MDN", "MDN (moonwalker descending neuron)": "MDN",
    "DNp09 (P9)": "DNp09", "DNg100 (BDN2)": "DNg100", "DNg97 (oDN1)": "DNg97", "DNg55 (BDN3)": "DNg55",
    "DNg75 (cDN1)": "DNg75", "DNaX": "DNae014",
    "P9 (DNp09)": "DNp09",
}

# Cande2018 wing_abdomen panels whose specific behaviour the same paper names (section 5, step 5)
CANDE_TEXT_RESOLVE = {"DNp10": "wings", "DNp29": "hind_legs"}

EXACT = """DNa01 DNa02 DNa04 DNa05 DNa07 DNa08 DNa10 DNb01 DNb02 DNb03 DNb05 DNb06 DNc02 DNd02 DNd03 DNg01 DNg03 DNg07 DNg08 DNg09
DNg10 DNg11 DNg13 DNg14 DNg15 DNg16 DNg17 DNg26 DNg27 DNg29 DNg30 DNp01 DNp02 DNp03 DNp04 DNp05 DNp06 DNp07 DNp09 DNp10
DNp11 DNp13 DNp15 DNp16 DNp17 DNp18 DNp20 DNp24 DNp25 DNp26 DNp27 DNp28 DNp29 DNp42 MDN aSP22
DNg100 DNg97 DNg55 DNg75 DNg79 DNp47 DNp60 DNpe050""".split()

MATCH = {u: (u, "exact", "high") for u in EXACT}
MATCH.update({
    "DNg02": ("DNg02_a;DNg02_b;DNg02_c;DNg02_d;DNg02_f;DNg02_g;DNg02_h", "family", "high"),
    "DNg12": ("DNg12_a;DNg12_b;DNg12_c;DNg12_d;DNg12_e", "family", "high"),
    "aDN1": ("DNg62", "synonym", "high"),
    "aDN2": ("DNge078", "synonym", "high"),
    "Mute": ("DNge172", "synonym", "high"),
    "Web": ("DNg74_a;DNg74_b", "synonym", "high"),
    "oviDN": ("oviDNa_a;oviDNa_b;oviDNb", "family", "high"),
    "vpoDN": ("DNp37", "synonym", "high"),
    "pIP10": ("DNp37", "cross_dataset", "uncertain"),
    "pMP2": ("DNp36", "cross_dataset", "uncertain"),
    "DNg25": ("", "", ""),
    "DNg28": ("", "", ""),
    "DNae014": ("", "", ""),
})
