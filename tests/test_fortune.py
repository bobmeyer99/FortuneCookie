import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugin import Controller
from fortunes import ALL, WORDS, word_number


def test_fortunes_are_complete_and_unique():
    assert len(WORDS) == 40 and len(ALL) == 200
    assert len({f for _, f in ALL}) == 200
    assert word_number(1) == 1 and word_number(5) == 1 and word_number(6) == 2 and word_number(200) == 40


def test_no_repeat_until_all_used():
    c = object.__new__(Controller)
    c.state = {}
    seen = [c._pick()[0] for _ in range(200)]
    assert sorted(seen) == list(range(1, 201))
    number, lucky = c._pick()
    assert 1 <= number <= 200 and len(set(lucky)) == 6


def test_message_fits_pushover():
    for n in range(1, 201):
        assert len(Controller._message(n, [44, 45, 46, 47, 48, 49])) <= 1024


def test_off_means_button_only():
    assert Controller._parse_time('off') is None


def test_send_day():
    assert Controller._parse_day('Monday') == {0} and Controller._parse_day('fri') == {4}
    assert Controller._parse_day('every day') == set(range(7))
    assert Controller._parse_day('someday') is None
