"""The skill landscape: what it counts as related, and that it draws what it counted."""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import sanggup_landscape as land

NAMES = ["Cooking", "Sewing", "Bikes", "Baking"]

SKILLS = [
    {
        "short": "Cooking",
        "tagline": "From your first dish to a full meal",
        "titles": ["Knife and heat basics"],
        "practice": ["Cook rice"],
    },
    {
        "short": "Sewing",
        "tagline": "Repair the clothes you already own",
        "titles": ["Thread and needle"],
        "practice": ["Hem a shirt"],
    },
    {
        "short": "Bikes",
        "tagline": "Keep a bicycle rolling through the year",
        "titles": ["Brakes and gears"],
        "practice": ["Fix a puncture"],
    },
    {
        "short": "Baking",
        "tagline": "Bread and cakes from your own oven",
        "titles": ["Knife and heat basics"],
        "practice": ["Bake bread"],
    },
]

JOINTS = [
    {"members": ["Cooking", "Baking"]},
    {"members": ["Cooking", "Sewing", "Bikes"]},
]


def test_tokens_drop_short_words_stopwords_and_punctuation():
    assert land.tokens("Cook rice, and then the pot!") == ["cook", "rice", "pot"]


def test_a_two_skill_step_is_the_strongest_signal():
    A = land.joint_signal(NAMES, JOINTS)
    assert A[0, 3] == 1.0
    assert A[3, 0] == 1.0
    assert A[0, 1] == 0.5
    assert A[1, 2] == 0.5
    assert A[1, 3] == 0.0


def test_a_step_naming_a_skill_that_is_not_here_is_left_out():
    A = land.joint_signal(NAMES, [{"members": ["Cooking", "Kite flying"]}])
    assert A.sum() == 0.0


def test_the_same_wording_in_two_skills_reads_as_related():
    same = [
        dict(s, tagline="Bread and cakes", titles=["Oven"], practice=["Bake"])
        for s in SKILLS
    ]
    B = land.text_signal(NAMES, same)
    assert not np.isnan(B).any()
    assert B[0, 0] == 0.0


def test_a_longer_name_gets_a_wider_chip():
    assert land.chip_w("Bikes") < land.chip_w("Kite flying")


def test_two_chips_on_top_of_each_other_clash_and_two_apart_do_not():
    P = np.array([[0.0, 0.0], [4.0, 0.0], [300.0, 300.0]])
    box = (0.0, 0.0, 40.0, land.CHIP_H)
    assert land.clash(box, 1, P, ["Bikes", "Sewing", "Baking"])
    assert not land.clash(box, 2, P, ["Bikes", "Sewing", "Baking"])


def test_the_fit_keeps_every_chip_inside_the_phone_width():
    P = np.array([[0.0, 0.0], [500.0, 300.0], [120.0, 900.0], [800.0, 40.0]])
    Q = land.fit(P, NAMES)
    assert Q.shape == (4, 2)
    for i, name in enumerate(NAMES):
        assert Q[i, 0] >= land.PAD
        assert Q[i, 0] + land.chip_w(name) <= land.WIDTH - land.PAD


def test_the_second_variant_draws_the_shared_steps_and_the_others_do_not():
    P = land.fit(
        np.array([[0.0, 0.0], [300.0, 100.0], [100.0, 300.0], [400.0, 400.0]]), NAMES
    )
    joints = [{"members": ["Cooking", "Baking"]}]
    one = land.svg(P, NAMES, joints, 1, 600.0)
    two = land.svg(P, NAMES, joints, 2, 600.0)
    assert "<line" not in one
    assert "<line" in two and "<circle" in two
    for name in NAMES:
        assert name in one


def test_main_writes_the_three_drawings_and_prints_the_numbers(
    tmp_path, monkeypatch, capsys
):
    data = tmp_path / "data.json"
    data.write_text(json.dumps({"skills": SKILLS, "joints": JOINTS}), encoding="utf-8")
    args = ["sanggup_landscape.py", "--data", str(data), "--out", str(tmp_path / "out")]
    monkeypatch.setattr(sys, "argv", args)
    land.main()
    out = capsys.readouterr().out
    assert "skills 4  joints 2" in out
    for variant in (1, 2, 3):
        path = tmp_path / "out" / f"v{variant}.svg"
        assert path.is_file()
        assert "<svg" in path.read_text(encoding="utf-8")


def test_two_chips_on_one_spot_are_pushed_apart():
    P = np.array([[0.0, 0.0], [0.0, 0.0], [200.0, 200.0], [400.0, 400.0]])
    Q = land.fit(P, NAMES)
    assert not np.allclose(Q[0], Q[1])


def test_a_name_too_wide_for_the_phone_stays_where_it_was():
    names = ["A" * 90, "Bikes"]
    P = np.array([[0.0, 0.0], [300.0, 300.0]])
    Q = land.fit(P, names)
    assert Q.shape == (2, 2)
    assert Q[0, 0] >= land.PAD
