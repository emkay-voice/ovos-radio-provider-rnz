"""RNZ's own words and times, unchanged, wherever the device is."""
import datetime
from zoneinfo import ZoneInfo

import pytest
from ovos_radio_provider_rnz import RNZProvider, read_day
from ovos_media_provider_radio.provider import fits

LANGS = ["ca-ES", "da-DK", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL", "pt-BR", "pt-PT", "sv-SE"]


def at(zone, *when):
    return int(datetime.datetime(*when, tzinfo=ZoneInfo(zone)).timestamp())


def xml(day):
    def item(clock, title, body=""):
        return f"<item><title>{title}</title><icon>x</icon><starts_at>{day}T{clock}:00+13:00</starts_at><body>\n <![CDATA[{body}]]>\n</body></item>"
    return "<schedule_events><license>CC</license>" + item("00:00", "All Night") + item("09:05", "Nine to Noon", "<p>News &amp; talk.</p> ") + \
        item("12:00", "Arts &amp; Culture", "<p>" + "long " * 80 + "</p>") + "</schedule_events>"


def test_a_day():
    night, noon, last = read_day(xml("2026-12-30"), datetime.date(2026, 12, 30))
    assert (night.title, night.start, night.end) == ("All Night", at("Pacific/Auckland", 2026, 12, 30), at("Pacific/Auckland", 2026, 12, 30, 9, 5))
    assert (noon.title, noon.about) == ("Nine to Noon", "News & talk.")
    assert (last.title, last.about, last.end) == ("Arts & Culture", "", at("Pacific/Auckland", 2026, 12, 31))     # never cut
    with pytest.raises(ValueError):
        read_day("<html>Client Challenge</html>", datetime.date(2026, 12, 30))


def test_a_danish_day_is_part_of_two_there():
    p, asked = RNZProvider(), []
    p.get = lambda address: asked.append(address) or xml(f"{address[-12:-8]}-{address[-8:-6]}-{address[-6:-4]}")
    start = at("Europe/Copenhagen", 2026, 12, 30)
    told = p.programmes(start, start + 86400, ["national", "concert", "other"])
    assert set(told) == {"national", "concert"} and len(told["national"]) == 6
    assert [r.start for r in told["national"]] == sorted(r.start for r in told["national"])
    assert sorted(asked)[2:] == [f"https://www.rnz.co.nz/national/schedules/202612{d}.xml" for d in (30, 31)]
    p.programmes(start + 86400, start + 2 * 86400, ["national"])
    assert len(asked) == 5        # the 31st is known already


def test_it_is_off_until_its_terms_are_read():
    assert sorted(RNZProvider.terms) == LANGS and all("rnz.co.nz" in t for t in RNZProvider.terms.values())


def test_its_stations_can_be_used():
    stations = RNZProvider().stations("da-DK", "DK")
    assert stations and all(not fits(s) and s.url.startswith("https://") and s.site.startswith("https://") for s in stations)
    assert any(s.main for s in stations) and RNZProvider.browser is False
