import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("record", Path(__file__).parent.parent / "record.py")
record = importlib.util.module_from_spec(spec)
spec.loader.exec_module(record)


def test_ass_time_never_shows_60_seconds():
    assert record.ass_time(59.999) == "0:01:00.00"
    assert record.ass_time(3599.997) == "1:00:00.00"
    assert record.ass_time(61.5) == "0:01:01.50"
    assert record.ass_time(-2) == "0:00:00.00"


def test_srt_time_rounds_milliseconds():
    assert record.srt_time(4.35) == "00:00:04,350"
    assert record.srt_time(2.07) == "00:00:02,070"
    assert record.srt_time(59.9996) == "00:01:00,000"
    assert record.srt_time(3661.5) == "01:01:01,500"


class FakeMouse:
    def __init__(self):
        self.moved = 0

    def wheel(self, dx, dy):
        self.moved += dy


class FakePage:
    def __init__(self):
        self.mouse = FakeMouse()


def test_scroll_moves_the_full_amount(monkeypatch):
    monkeypatch.setattr(record.time, "sleep", lambda s: None)
    for n in (30, 70, 800, -50):
        page = FakePage()
        record.do_actions(page, {"scroll": n}, Path("."))
        assert page.mouse.moved == n
