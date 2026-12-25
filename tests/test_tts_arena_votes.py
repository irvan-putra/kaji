"""The arena vote simulation, checked on small inputs and run as the page runs it."""

import math
import runpy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import tts_arena_votes as sim

ROOT = Path(__file__).resolve().parent.parent


def test_fit_recovers_a_clear_order():
    outcomes = [("model-0", "model-1")] * 40 + [("model-1", "model-0")] * 10
    theta = sim.fit(outcomes)
    assert theta[0] > theta[1]


def test_fit_with_no_votes_is_all_zero():
    assert sim.fit([]) == [0.0] * len(sim.MODELS)


def test_fit_places_an_unplayed_model_between_the_ones_that_played():
    theta = sim.fit([("model-0", "model-1")] * 20)
    assert theta[1] < theta[2] < theta[0]


def test_fit_accepts_its_own_model_list():
    theta = sim.fit([("a", "b")] * 10, models=("a", "b"))
    assert theta[0] > theta[1]


def test_half_widths_shrink_with_votes():
    few = [("model-0", "model-1")] * 10
    many = [("model-0", "model-1")] * 400
    assert (
        sim.half_widths(few, sim.fit(few))[0] > sim.half_widths(many, sim.fit(many))[0]
    )


def test_half_widths_need_two_models_with_games():
    bounds = sim.half_widths([("model-0", "model-0")], [0.0] * len(sim.MODELS))
    assert all(math.isinf(value) for value in bounds)


def test_half_widths_accept_their_own_model_list():
    outcomes = [("a", "b")] * 20
    bounds = sim.half_widths(
        outcomes, sim.fit(outcomes, models=("a", "b")), models=("a", "b")
    )
    assert len(bounds) == 2
    assert bounds[0] > 0


def test_invert_of_the_identity_is_the_identity():
    assert sim._invert([[1.0, 0.0], [0.0, 1.0]]) == [[1.0, 0.0], [0.0, 1.0]]


def test_votes_are_reproducible_from_the_seed():
    assert sim.votes(20, seed=1) == sim.votes(20, seed=1)
    assert sim.votes(20, seed=1) != sim.votes(20, seed=2)


def test_votes_only_name_models_that_exist():
    outcomes = sim.votes(30)
    assert len(outcomes) == 30
    assert all(
        winner in sim.MODELS and loser in sim.MODELS for winner, loser in outcomes
    )


def test_row_reports_a_width_a_top_and_a_pair_rate():
    total, width, top, pairs = sim.row(2400, runs=2)
    assert total == 2400
    assert width > 0
    assert 0.0 <= top <= 1.0
    assert 0.0 <= pairs <= 1.0


def test_table_prints_a_header_and_one_line_per_row():
    rows = [(600, 81.0, 0.05, 0.70), (9600, 21.0, 1.0, 0.92)]
    text = sim.table(rows)
    lines = text.splitlines()
    assert lines[0].startswith("votes")
    assert len(lines) == 3
    assert "1,600" in lines[2]


def test_main_prints_the_table(capsys):
    assert sim.main((600,)) == 0
    out = capsys.readouterr().out
    assert "95% interval" in out
    assert "600" in out


def test_the_script_runs_as_the_workflow_would(monkeypatch):
    monkeypatch.setattr(sys, "argv", [str(ROOT / "tools" / "tts_arena_votes.py")])
    with pytest.raises(SystemExit) as stop:
        runpy.run_path(str(ROOT / "tools" / "tts_arena_votes.py"), run_name="__main__")
    assert stop.value.code == 0
