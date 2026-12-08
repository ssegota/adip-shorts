# ADIP YouTube Shorts

Raspored objava reelsa Astronomskog društva „Istra” Pula na kanalu @ADIP1973.

- `plan.json`: svih 160 reelsa s naslovom, opisom i datumom objave (18:00). Generira ga `youtube/raspored.py` u ADIP_promo.
- `feed.xml`: RSS koji GitHub Actions svaki dan nakon 18:00 dopuni novim reelom. Zapier ga čita i objavljuje na YouTube.
- Videi su u izdanju [v1](https://github.com/ssegota/adip-shorts/releases/tag/v1).
