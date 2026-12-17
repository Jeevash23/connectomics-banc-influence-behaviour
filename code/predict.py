"""From per-neuron wiring profiles to behaviour-class scores for each outcome unit (PROTOCOL.md, section 5).

1. Each predictor gives, for every descending neuron, one score per effector group. Influence and the
   strongest-path baseline sum raw values over the group's effector neurons and apply BANC's adjustment
   max(0, ln(sum) + 24); the hop baseline averages 1/h over the group's neurons; the neuropil baseline is a
   fraction of output synapses.
2. An outcome unit (a descending-neuron type as the literature names it, mapped to one or more BANC types) gets
   the mean profile over its neurons in the wiring.
3. Each group's scores are standardised with the mean and SD over the reference types: every BANC descending
   type with at least one neuron in the measured wiring, each type weighted once. The reference set never
   depends on outcomes. A group with no spread across the reference types is dropped.
4. A class's score is the mean standardised score of its signature groups minus the mean of the other groups.
"""
import numpy as np
import pandas as pd

# Grouping A (primary): effector groups built from BANC's published effector sub-classes.
GROUPS = {
    'front_leg': ['front_leg_motor_neuron'],
    'middle_leg': ['middle_leg_motor_neuron'],
    'hind_leg': ['hind_leg_motor_neuron'],
    'wing': ['wing_power_motor_neuron', 'wing_steering_motor_neuron', 'wing_tension_motor_neuron',
             'haltere_power_neuron', 'haltere_steering_neuron'],
    'neck': ['neck_pitch_motor_neuron', 'neck_roll_motor_neuron', 'neck_roll_pitch_motor_neuron',
             'neck_yaw_motor_neuron'],
    'abdomen': ['abdomen_neurosecretory_cell', 'abd_Dsx_OA', 'ab-PDF', 'abdomen_strand_neuron'],
}

# Grouping B (secondary): all efferent neurons by BANC's body_part_effector annotation, including the 298
# efferent neurons that have no sub-class and so are missing from the published table.
BODY_PARTS = {
    'front_leg': ['front_leg'],
    'middle_leg': ['middle_leg'],
    'hind_leg': ['hind_leg'],
    'wing': ['wing', 'haltere'],
    'neck': ['neck'],
    'abdomen': ['abdomen', 'reproductive_tract', 'uterus'],
}

# Output-neuropil baseline: v2 synapse-table neuropils holding each group's motor neurons. Other neuropils
# (brain, IntTct, LTct, Tct, mVAC, AMNP and the rest) belong to no group.
NEUROPILS = {
    'ProNM-T1': 'front_leg', 'LNp_T1': 'front_leg',
    'MesoNM-T2': 'middle_leg', 'LNp_T2': 'middle_leg',
    'MetaNM-T3': 'hind_leg', 'LNp_T3': 'hind_leg',
    'WTct': 'wing', 'WTct_UTct_T2': 'wing', 'HTct': 'wing', 'HTct_UTct_T3': 'wing',
    'NTct': 'neck', 'NTct_UTct_T1': 'neck',
    'ABDNM': 'abdomen', 'ANm': 'abdomen',
}

# Behaviour classes and the effector groups each mainly uses (its signature). PROTOCOL.md, section 3.
CLASSES = {
    'all_legs': ['front_leg', 'middle_leg', 'hind_leg'],
    'front_legs': ['front_leg'],
    'hind_legs': ['hind_leg'],
    'wings': ['wing'],
    'takeoff': ['middle_leg', 'wing'],
    'abdomen': ['abdomen'],
    'neck': ['neck'],
}


def group_members(effector_sets):
    """Grouping A: effector group -> root IDs, from BANC's effector sub-class sets."""
    return {g: np.concatenate([np.asarray(effector_sets.get(k, []), dtype=object) for k in subs])
            for g, subs in GROUPS.items()}


def body_part_members(meta):
    """Grouping B: effector group -> root IDs of efferent neurons with the listed body_part_effector."""
    eff = meta[meta['flow'] == 'efferent']
    return {g: eff.index[eff['body_part_effector'].isin(parts)].to_numpy() for g, parts in BODY_PARTS.items()}


def group_raw_from_subclasses(per_neuron_subclass):
    """per_neuron_subclass: DataFrame (neuron x effector sub-class) of summed raw influence, as in BANC's table.
    The sum over a group's neurons is the sum of its sub-class sums."""
    out = {}
    for g, subs in GROUPS.items():
        cols = [c for c in subs if c in per_neuron_subclass.columns]
        out[g] = per_neuron_subclass[cols].sum(axis=1) if cols else 0.0
    return pd.DataFrame(out, index=per_neuron_subclass.index)


def adjusted(raw):
    with np.errstate(divide='ignore'):
        return np.maximum(0.0, np.log(raw) + 24.0)


def type_profiles(per_neuron, neuron_type):
    t = neuron_type.reindex(per_neuron.index)
    keep = t.notna()
    return per_neuron[keep].groupby(t[keep]).mean()


def unit_profiles(per_neuron, members):
    """members: dict unit -> list of neuron IDs. Mean over the unit's neurons present in per_neuron."""
    rows = {}
    for u, ids in members.items():
        sub = per_neuron.reindex([i for i in ids if i in per_neuron.index])
        rows[u] = sub.mean() if len(sub) else pd.Series(np.nan, index=per_neuron.columns)
    return pd.DataFrame(rows).T.reindex(columns=per_neuron.columns)


def class_scores(z):
    """z: DataFrame (unit x group) of standardised group scores. Returns DataFrame (unit x class)."""
    out = {}
    for c, sig in CLASSES.items():
        inside = [g for g in sig if g in z.columns]
        outside = [g for g in z.columns if g not in sig]
        out[c] = (z[inside].mean(axis=1) - z[outside].mean(axis=1)) if inside and outside else np.nan
    return pd.DataFrame(out, index=z.index)


def unit_scores(per_neuron, neuron_type, reference_types, members):
    """Steps 2-4 for one predictor: per-neuron group scores -> class scores per outcome unit."""
    ref = type_profiles(per_neuron, neuron_type).reindex(reference_types).dropna(how='all')
    mu, sd = ref.mean(), ref.std(ddof=0)
    ok = sd > 0
    z = (unit_profiles(per_neuron, members).loc[:, ok] - mu[ok]) / sd[ok]
    return class_scores(z)
