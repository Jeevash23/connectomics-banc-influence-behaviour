"""Draw the Study 2 figures of the merged paper (version 8) from the saved outputs in this repository.

The paper's copy of the study's paper/make_figures.py, with its paths set for this repository. Reads only.
Writes posthoc/figures/study2-contrasts.pdf and posthoc/figures/study2-class-scores.pdf.

Figure 1: every pre-set contrast of the primary endpoint (measured influence minus each null family's mean and
minus each baseline), with its 95% bootstrap interval and the practical margin, from results/analysis.json.
Figure 2: the measured class score of every unit for each eligible class, from results/unit_scores.csv. Units of
the class are drawn against all other units. Filled markers are the units that secondary analysis S3 removes
(built from the types BANC's authors used to choose their cut-off), from results/followups.json.

Usage (needs numpy and matplotlib):  python posthoc/make_figures_study2.py
"""
import csv, json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

PAPER = Path(__file__).resolve().parent   # posthoc/
STUDY = PAPER.parent                       # the top of the repository
R = STUDY / 'results'
OUT = PAPER / 'figures'
OUT.mkdir(exist_ok=True)

INK, GREY, RED, BAND = '#1a1a1a', '#8c8c8c', '#c0392b', '#ececec'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8.5, 'axes.linewidth': 0.6,
                     'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.edgecolor': '#555555',
                     'pdf.fonttype': 42})
META = {'CreationDate': None, 'Producer': None, 'Creator': None}

A = json.loads((R / 'analysis.json').read_text())
P = A['primary']
MARGIN = 0.05


def figure_contrasts():
    rows = [('N1 weight shuffle', 'vs_N1'), ('N2 degree-preserving', 'vs_N2'), ('N3 cell-type block', 'vs_N3'),
            ('N4 boundary', 'vs_N4'), ('B1 hop distance', 'vs_B1_hop'), ('B2 output neuropil', 'vs_B2_neuropil'),
            ('B3 strongest path', 'vs_B3_path')]
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    ax.axvspan(-MARGIN, MARGIN, color=BAND, zorder=0, lw=0)
    ax.axvline(0, color='#555555', lw=0.6, zorder=1)
    for i, (label, key) in enumerate(rows):
        c = P[key]
        y = len(rows) - 1 - i + (0.0 if i < 4 else -0.6)
        ax.plot(c['ci95'], [y, y], color=INK, lw=1.6, solid_capstyle='round', zorder=2)
        ax.plot([c['estimate']], [y], 'o', ms=6, color=INK, mec='white', mew=1.2, zorder=3)
        ax.text(-0.115, y, label, ha='right', va='center', fontsize=8.5)
    ax.set_yticks([])
    ax.set_xlim(-0.10, 0.33)
    ax.set_ylim(-1.3, len(rows) - 0.4)
    ax.set_xlabel('Measured influence minus comparator (macro-AUROC)')
    ax.text(0.0, len(rows) - 0.55, 'margin $\\pm$0.05', ha='center', va='bottom', fontsize=7.5, color='#555555')
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    fig.subplots_adjust(left=0.30, right=0.98, bottom=0.17, top=0.97)
    fig.savefig(OUT / 'study2-contrasts.pdf', metadata=META)
    plt.close(fig)


def figure_class_scores():
    rows = list(csv.DictReader(open(R / 'unit_scores.csv')))
    removed = set(json.loads((R / 'followups.json').read_text())['s3_composition']['removed']['units_list'])
    names = {'all_legs': 'All legs', 'front_legs': 'Front legs', 'wings': 'Wings', 'abdomen': 'Abdomen'}
    classes = P['classes']
    rng = np.random.default_rng(1)
    fig, axes = plt.subplots(1, len(classes), figsize=(6.3, 2.6), sharey=True)
    for ax, c in zip(axes, classes):
        for x, pos in ((0, True), (1, False)):
            sub = [r for r in rows if (r['primary_class'] == c) == pos]
            ys = np.array([float(r[f'M:{c}']) for r in sub])
            xs = x + rng.uniform(-0.18, 0.18, len(sub))
            col = RED if pos else GREY
            filled = np.array([r[''] in removed for r in sub])
            ax.scatter(xs[filled], ys[filled], s=16, color=col, edgecolors='white', linewidths=0.5, zorder=3)
            ax.scatter(xs[~filled], ys[~filled], s=16, facecolors='white', edgecolors=col, linewidths=0.9, zorder=3)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(['this\nclass', 'other\nunits'])
        ax.set_xlim(-0.55, 1.55)
        ax.set_title(f"{names[c]}\nAUROC {P['measured']['per_class'][c]:.3f}", fontsize=8.5)
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
    axes[0].set_ylabel('Class score (measured influence)')
    fig.subplots_adjust(left=0.10, right=0.99, bottom=0.2, top=0.84, wspace=0.12)
    fig.savefig(OUT / 'study2-class-scores.pdf', metadata=META)
    plt.close(fig)


if __name__ == '__main__':
    figure_contrasts()
    figure_class_scores()
    print('figures written:', sorted(p.name for p in OUT.glob('study2-*.pdf')))
