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
        assert len(Controller._message('x' * 300, word_number(n), [44, 45, 46, 47, 48, 49])) <= 1024


def test_off_means_button_only():
    assert Controller._parse_time('off') is None


def test_send_day():
    assert Controller._parse_day('Monday') == {0} and Controller._parse_day('fri') == {4}
    assert Controller._parse_day('every day') == set(range(7))
    assert Controller._parse_day('someday') is None


class _Reply:
    def __init__(self, code, data):
        self.status_code, self.data = code, data

    def json(self):
        return self.data


def _fetch(monkeypatch, reply):
    import requests
    import plugin
    monkeypatch.setattr(plugin, 'LOGGER', type('L', (), {'warning': lambda *a: None})(), raising=False)
    monkeypatch.setattr(requests, 'get', lambda *a, **k: reply)
    c = object.__new__(Controller)
    c.state = {}
    return c._fetch_online()


def test_online_fortune(monkeypatch):
    reply = _Reply(200, {'text': ' Good  &amp; true. ', 'numbers': '12, 43, 32, 60, 64, 49'})
    assert _fetch(monkeypatch, reply) == ('Good & true.', [12, 43, 32, 60, 64, 49])


def test_falls_back_when_site_is_down(monkeypatch):
    assert _fetch(monkeypatch, _Reply(503, {})) is None
    assert _fetch(monkeypatch, _Reply(200, {'text': ''})) is None


def test_words_do_not_repeat():
    c = object.__new__(Controller)
    c.state = {}
    assert sorted(c._pick_word() for _ in range(40)) == list(range(1, 41))


def test_fortune_words_become_the_label():
    c = object.__new__(Controller)
    c.state, sent, shown = {}, [], {}
    c.poly = type('P', (), {'updateJsonProfile': lambda s, p, o: sent.append(p)})()
    c._save_state = lambda: None
    c.setDriver = lambda d, v, **k: shown.__setitem__(d, v)
    for i in range(12):
        c._show(201, [1], 1, 'fortune %d' % i)
        names = sent[-1]['editors'][0]['ranges'][0]['names']
        assert names[str(shown['FORTUNE'])] == 'fortune %d' % i
    c._show(201, [1], 1, 'fortune 11')
    assert shown['FORTUNE'] == 2 and len(names) == 11
