"""Draw the Sanggup skill landscape used on the Kaji review page.

Reads a snapshot of data.js (skills and the 22 shared steps), places the 25
skills so that distance means relatedness, and writes the three drawings the
page shows. Prints the numbers quoted on the page so they can be checked.

Usage:
    python3 tools/sanggup_landscape.py --out /tmp/landscape

The snapshot is tools/sanggup_landscape_data.json: taglines, stage titles and
practice text for the 25 paths, plus the member list of every shared step.
"""

import argparse
import json
import math
import re

import numpy as np

STOP = set(
    """a an the and or of to in on for with at by from as is are was were be been
    being it its this that these those you your yours we our us they them their
    he she his her i me my not no so if then than there here what which who whom
    when where why how all any both each few more most other some such only own
    same too very can will just should now do does did doing done have has had
    having but about into over under again further once during before after above
    below up down out off between through against because while until upon within
    without one two three""".split()
)


def tokens(text):
    text = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return [w for w in text.split() if len(w) > 2 and w not in STOP]


def joint_signal(names, joints):
    """Weight a shared step by 1/(members-1): a two-skill step is the strongest."""
    index = {n: i for i, n in enumerate(names)}
    A = np.zeros((len(names), len(names)))
    for joint in joints:
        members = [m for m in joint["members"] if m in index]
        if len(members) < 2:  # a step nobody here shares says nothing
            continue
        weight = 1.0 / (len(members) - 1)
        for i, a in enumerate(members):
            for b in members[i + 1 :]:
                A[index[a], index[b]] += weight
                A[index[b], index[a]] += weight
    top = A.max()
    return A / top if top > 0 else A  # no shared step at all: no signal, not a nan


def text_signal(names, skills):
    """Centred tf-idf cosine, so shared domain vocabulary stops dominating."""
    docs = []
    for skill in skills:
        text = (skill["tagline"] + " ") * 2
        text += " ".join(skill["titles"]) + " " + " ".join(skill["practice"])
        docs.append(tokens(text))
    vocab = sorted({w for d in docs for w in d})
    col = {w: i for i, w in enumerate(vocab)}
    X = np.zeros((len(docs), len(vocab)))
    for row, doc in enumerate(docs):
        for w in doc:
            X[row, col[w]] += 1
    X = 1 + np.log(X, where=X > 0, out=np.zeros_like(X))
    idf = np.log((1 + len(docs)) / (1 + (X > 0).sum(axis=0))) + 1
    X = X * idf
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    Xc = X - X.mean(axis=0)
    Xc = Xc / np.maximum(np.linalg.norm(Xc, axis=1, keepdims=True), 1e-9)
    B = np.clip(Xc @ Xc.T, 0, None)
    np.fill_diagonal(B, 0.0)
    top = B.max()
    return B / top if top > 0 else B  # nothing shared at all: no signal, not a nan


def layout(names, A, B, w_joint=0.6, w_text=0.4, iterations=2600):
    """Springs where the evidence is, repulsion everywhere."""
    n = len(names)
    tied = [(i, k, A[i, k]) for i in range(n) for k in range(i + 1, n) if A[i, k] > 0]
    above = [(i, k) for i in range(n) for k in range(i + 1, n) if B[i, k] >= 0.30]
    text = [(i, k) for i, k in above if A[i, k] == 0]
    springs = [(i, k, 62.0 + 14.0 * (1 - A[i, k])) for i, k, _ in tied]
    springs += [(i, k, 285.0) for i, k in text]

    # start on a circle ordered by the joint graph, so the result is deterministic
    adj = {i: set() for i in range(n)}
    for i, k, _ in tied:
        adj[i].add(k)
        adj[k].add(i)
    seen, components = set(), []
    for start in range(n):
        if start in seen:
            continue
        stack, comp = [start], []
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            comp.append(u)
            stack.extend(sorted(adj[u] - seen, reverse=True))
        components.append(comp)
    components.sort(key=len, reverse=True)
    flat = [i for comp in components for i in comp]
    P = np.zeros((n, 2))
    for r, i in enumerate(flat):
        angle = 2 * math.pi * r / n
        P[i] = [math.cos(angle) * 300, math.sin(angle) * 300]
    for _ in range(iterations):
        F = np.zeros_like(P)
        dd = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=2)
        np.fill_diagonal(dd, 1e-6)
        rep = (300.0**2) / dd**2
        np.fill_diagonal(rep, 0)
        dirs = P[:, None, :] - P[None, :, :]
        F += (dirs * (rep / dd)[:, :, None]).sum(axis=1)
        for i, k, length in springs:
            v = P[k] - P[i]
            dist = np.linalg.norm(v) or 1e-6
            pull = (dist - length) * 0.11
            unit = v / dist
            F[i] += unit * pull
            F[k] -= unit * pull
        F -= P * 0.0025
        P = P + F * 0.5
        P = P - P.mean(axis=0)
    return P, tied, above


FONT = 10.5
CHIP_H = 19.0
WIDTH = 390.0
PAD = 6.0


def chip_w(name):
    return 12 + len(name) * FONT * 0.55


def fit(P, names, target_h=600.0):
    """Uniform scale to the phone width, then move chips off each other."""
    P = P - P[:, :2].min(axis=0)
    maxw = max(chip_w(n) for n in names)
    scale = min(
        (WIDTH - 2 * PAD - maxw) / max(P[:, 0].max(), 1e-9),
        (target_h - 2 * PAD - CHIP_H) / max(P[:, 1].max(), 1e-9),
    )
    P = P * scale + np.array([PAD + 5, PAD + 8])
    Q = P.copy()
    placed = []
    order = np.argsort(np.linalg.norm(P - P.mean(axis=0), axis=1))
    for i in order:
        i = int(i)
        tx, ty = float(P[i, 0]), float(P[i, 1])
        spot = None
        for ring in range(0, 70):
            if ring == 0:
                candidates = [(tx, ty)]
            else:
                candidates = [
                    (
                        tx + math.cos(2 * math.pi * a / 12) * ring * 4.5,
                        ty + math.sin(2 * math.pi * a / 12) * ring * 4.5,
                    )
                    for a in range(12)
                ]
            for x, y in candidates:
                if x < PAD or x + chip_w(names[i]) > WIDTH - PAD:
                    continue
                box = (x, y, x + chip_w(names[i]), y + CHIP_H)
                if not any(clash(box, j, Q, names) for j in placed):
                    spot = (x, y)
                    break
            if spot:
                break
        if spot is None:
            spot = (tx, ty)
        Q[i, 0], Q[i, 1] = spot
        placed.append(i)
    return Q


def clash(box, j, P, names):
    other = (P[j, 0], P[j, 1], P[j, 0] + chip_w(names[j]), P[j, 1] + CHIP_H)
    return min(box[2], other[2]) - max(box[0], other[0]) > -6 and (
        min(box[3], other[3]) - max(box[1], other[1]) > -6
    )


def svg(P, names, joints, variant, height):
    pos = {names[i]: (float(P[i, 0]), float(P[i, 1])) for i in range(len(names))}
    out = [
        f'<svg viewBox="0 0 {WIDTH:.0f} {height:.0f}" width="100%" role="img" '
        'aria-label="Skill landscape">',
        '<rect width="100%" height="100%" fill="#fbf9f4"/>',
    ]
    if variant == 2:
        for joint in joints:
            members = [m for m in joint["members"] if m in pos]
            cx = sum(pos[m][0] + chip_w(m) / 2 for m in members) / len(members)
            cy = sum(pos[m][1] + CHIP_H / 2 for m in members) / len(members)
            for m in members:
                x, y = pos[m]
                out.append(
                    f'<line x1="{x + chip_w(m) / 2:.1f}" y1="{y + CHIP_H / 2:.1f}" '
                    f'x2="{cx:.1f}" y2="{cy:.1f}" stroke="#2f6b5b" stroke-width="1" '
                    'opacity="0.45"/>'
                )
            out.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.4" fill="#2f6b5b" '
                'opacity="0.7"/>'
            )
    for i, name in enumerate(names):
        x, y = P[i]
        w = chip_w(name)
        out.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{CHIP_H:.0f}" '
            f'rx="{CHIP_H / 2:.0f}" fill="#ffffff" stroke="#a8b6ad" stroke-width="1"/>'
        )
        out.append(
            f'<text x="{x + w / 2:.1f}" y="{y + CHIP_H / 2 + 3.7:.1f}" '
            'text-anchor="middle" font-family="system-ui,sans-serif" '
            f'font-size="{FONT}" fill="#202b29">{name}</text>'
        )
    out.append("</svg>")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="tools/sanggup_landscape_data.json")
    parser.add_argument("--out", default="/tmp/landscape")
    args = parser.parse_args()

    snapshot = json.load(open(args.data))
    names = [s["short"] for s in snapshot["skills"]]
    A = joint_signal(names, snapshot["joints"])
    B = text_signal(names, snapshot["skills"])
    P, tied, text_pairs = layout(names, A, B)
    P = fit(P, names)
    height = float(P[:, 1].max() + CHIP_H + 12)

    dd = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=2)
    drawn_tied = [dd[i, k] for i, k, _ in tied]
    drawn_untied = [
        dd[i, k]
        for i in range(len(names))
        for k in range(i + 1, len(names))
        if A[i, k] == 0
    ]
    print(f"skills {len(names)}  joints {len(snapshot['joints'])}")
    print(f"pairs sharing a step {len(tied)} of {len(names) * (len(names) - 1) // 2}")
    print(f"pairs above the description threshold {len(text_pairs)}")
    print(
        f"drawn apart: shares a step {np.mean(drawn_tied):.0f}px, none {np.mean(drawn_untied):.0f}px"
    )

    import os

    os.makedirs(args.out, exist_ok=True)
    for variant in (1, 2, 3):
        path = os.path.join(args.out, f"v{variant}.svg")
        with open(path, "w") as handle:
            handle.write(svg(P, names, snapshot["joints"], variant, height))
        print("wrote", path)


if __name__ == "__main__":
    main()
