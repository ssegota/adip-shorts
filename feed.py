#!/usr/bin/env python3
"""Writes feed.xml: every reel from plan.json whose publish time (Europe/Zagreb) has passed, plus one sample item.

Zapier ("RSS by Zapier: New Item in Feed" -> "YouTube: Upload Video") uploads each new item once.
The sample item is in the feed before the Zap is turned on, so Zapier only uses it to show the fields.
`python3 feed.py --test` runs the self-check.
"""
import datetime, json, sys, zoneinfo
import xml.etree.ElementTree as ET
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

DIR = Path(__file__).parent
ZG = zoneinfo.ZoneInfo('Europe/Zagreb')
REL = 'https://github.com/ssegota/adip-shorts/releases/download/v1/'
SAMPLE = dict(id='uzorak', title='Uzorak za postavljanje (ne objavljuje se)', file='uzorak.mp4', date='2026-12-01T12:00',
              desc='Ovaj zapis služi samo da Zapier pokaže polja. Nikad se ne objavljuje.\n\n#adip #pula')


def when(r):
    return datetime.datetime.fromisoformat(r['date']).replace(tzinfo=ZG)


def feed(plan, now):
    items = [r for r in plan if when(r) <= now][-20:][::-1] + [SAMPLE]  # newest first; Zapier only needs new ones
    xml = ''.join(f"""
  <item>
   <guid isPermaLink="false">adip-{r['id']}</guid>
   <title>{escape(r['title'])}</title>
   <link>{REL}{r['file']}</link>
   <enclosure url="{REL}{r['file']}" type="video/mp4" length="0"/>
   <description>{escape(r['desc'])}</description>
   <pubDate>{format_datetime(when(r))}</pubDate>
  </item>""" for r in items)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
 <channel>
  <title>ADIP YouTube Shorts</title>
  <link>https://www.adip.hr/</link>
  <description>Raspored objava za kanal @ADIP1973</description>{xml}
 </channel>
</rss>
"""


if __name__ == '__main__':
    plan = json.loads((DIR / 'plan.json').read_text())
    if '--test' in sys.argv:
        ids = lambda x: [i.findtext('guid') for i in ET.fromstring(x).iter('item')]
        assert ids(feed(plan, when(plan[0]) - datetime.timedelta(minutes=1))) == ['adip-uzorak']
        assert ids(feed(plan, when(plan[2]))) == [f"adip-{plan[k]['id']}" for k in (2, 1, 0)] + ['adip-uzorak']
        assert len(ids(feed(plan, when(plan[-1])))) == 21
        assert len({r['id'] for r in plan}) == len(plan) and all(when(a) < when(b) for a, b in zip(plan, plan[1:]))
        sys.exit(print('feed.py: self-check OK'))
    (DIR / 'feed.xml').write_text(feed(plan, datetime.datetime.now(ZG)))
