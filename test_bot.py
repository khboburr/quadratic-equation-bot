import importlib.util
import os
from fractions import Fraction
from pathlib import Path


def load_bot(tmp_path):
    os.environ["DB_PATH"] = str(tmp_path / "test.db")
    spec = importlib.util.spec_from_file_location("bot", Path(__file__).resolve().parent / "bot.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_parse(tmp_path):
    q = load_bot(tmp_path)
    assert q.parse_coefficients("a = 1, b = -1, c = 1") == (1, -1, 1)
    assert q.parse_coefficients("a=2,b=0.5,c=-3") == (2, Fraction(1, 2), -3)
    assert q.parse_coefficients("a = 1, b = 2") is None


def test_solve(tmp_path):
    q = load_bot(tmp_path)
    assert q.solve(1, -3, 2) == "x1 = <i>2</i>\n\nx2 = <i>1</i>"
    assert q.solve(1, 2, 1) == "x = <i>-1</i>"
    assert q.solve(2, 1, -1) == "x1 = <i>0.5</i>\n\nx2 = <i>-1</i>"
    assert q.solve(3, -1, 0) == "x1 = <i>1/3</i>\n\nx2 = <i>0</i>"
    assert q.solve(1, 0, 1) == q.NO_ROOTS
    assert q.solve(0, 2, -4) == "x = <i>2</i>"
    assert q.solve(0, 0, 5) == q.NOT_AN_EQUATION
    assert "√5" in q.solve(1, -1, -1)
