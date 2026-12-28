# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Radio New Zealand for ovos-media-provider-radio: RNZ National and RNZ Concert with their programmes, about a week ahead.

RNZ publishes its programme schedules as XML, one file a day and station, under Creative Commons BY-ND 3.0 New Zealand, and
lets software use them when the information isn't changed and Radio New Zealand Limited is credited with a link. So titles and
times are passed on just as they are, and a text too long to show whole is left out, not cut. Off until the user has read
the terms (`terms`).
"""
import datetime
import html
import json
import re
import time
from pathlib import Path
from zoneinfo import ZoneInfo

from ovos_media_provider_radio.provider import Programme, RadioProvider, Station, fetch

GUIDE = "https://www.rnz.co.nz/{station}/schedules/{day:%Y%m%d}.xml"
STREAM = "https://rnz.streamguys1.com/{station}/{station}/playlist.m3u8"        # as on rnz.co.nz/national
ZONE = ZoneInfo("Pacific/Auckland")
#: says who is asking
AGENT = {"User-Agent": "ovos-radio-provider-rnz (+https://github.com/emkay-voice/ovos-radio-provider-rnz)"}
STATIONS = {"national": ("RNZ National", ["radio new zealand", "radio new zealand national", "rnz"]),
            "concert": ("RNZ Concert", ["radio new zealand concert"])}
#: the skill keeps this many letters about a programme
ROOM = 300


def days(start, end):
    """The station's own days that touch the time from `start` to `end`."""
    day, last = (datetime.datetime.fromtimestamp(t, ZONE).date() for t in (start, end - 1))
    return [day + datetime.timedelta(days=i) for i in range((last - day).days + 1)]


def read_day(text, day):
    """[Programme] of one day's file. A programme lasts until the next one, the last until midnight."""
    items = []
    for item in re.findall(r"<item>(.*?)</item>", text, re.S):
        title, begins = re.search(r"<title>(.*?)</title>", item, re.S), re.search(r"<starts_at>(.*?)</starts_at>", item)
        body = re.search(r"<body>\s*<!\[CDATA\[(.*?)\]\]>", item, re.S)
        about = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body[1])).split()) if body else ""
        if title and begins and title[1].strip():
            items.append((int(datetime.datetime.fromisoformat(begins[1]).timestamp()), html.unescape(title[1]).strip(), about))
    if not items:
        raise ValueError("RNZ's schedule looks different than it did")
    items.sort()
    midnight = datetime.datetime.combine(day + datetime.timedelta(days=1), datetime.time(), ZONE).timestamp()
    ends = [i[0] for i in items[1:]] + [int(midnight)]
    return [Programme(at, title, end, about if len(about) <= ROOM else "") for (at, title, about), end in zip(items, ends) if end > at]


class RNZProvider(RadioProvider):
    name, title = "rnz", "RNZ"
    why = "RNZ's programme schedules are published under CC BY-ND 3.0 NZ, and its terms let software use them unchanged, with credit."
    terms = json.loads((Path(__file__).parent / "terms.json").read_text(encoding="utf-8"))
    days = 1
    browser = False
    get = staticmethod(lambda address: fetch(address, **AGENT).decode("utf-8", "replace"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._seen = {}

    def _once(self, key, make):
        """What a page says, read once an hour at most: a day here is part of two days there."""
        made, said = self._seen.get(key, (0, None))
        if time.time() - made > 3600:
            said = make()
            self._seen[key] = (time.time(), said)
        return said

    def stations(self, lang, country):
        return [Station(id_, name, "Radio New Zealand Limited", STREAM.format(station=id_), says, f"https://www.rnz.co.nz/{id_}")
                for id_, (name, says) in STATIONS.items()]

    def programmes(self, start, end, stations):
        return {s: [p for day in days(start, end)
                    for p in self._once((s, day), lambda s=s, day=day: read_day(self.get(GUIDE.format(station=s, day=day)), day))]
                for s in stations if s in STATIONS}
