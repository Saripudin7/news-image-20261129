# news-image-20261129 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/Saripudin7/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/Saripudin7/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One 1024×1024 infographic summing up the world's news of **Sunday 29 November 2026**,
as reported on that day. Six stories, six regions and fields:

1. **Spain · Politics** — The People's Party and far-right Vox win a parliamentary
   majority; PM Pedro Sánchez concedes defeat after eight years in office. *Reuters*
2. **Strait of Hormuz · Conflict** — Two oil tankers strike naval mines in the Strait;
   US forces say they destroyed an Iranian drone laying mines. *US CENTCOM, Iran (IRGC)*
3. **Ukraine · War** — Russia says it shot down 1,246 Ukrainian drones overnight;
   strikes across Ukraine kill at least 10 people. *Reuters*
4. **Myanmar · Conflict** — Military airstrikes kill more than 50 people over the
   weekend, including guests at a wedding in Mobye. *Wire reports (One Turn, Hansen Intel)*
5. **DR Congo · Health** — The death toll in Congo's Ebola outbreak passes 6,000,
   government data shows. *Reuters*
6. **China · Space** — China's Shenzhou-23 undocks from Tiangong with the first
   Pakistani astronaut aboard, beginning its return to Earth. *Xinhua via Reuters*

Plus an "Also today" ticker: Pakistan sends troops to Saudi Arabia after Houthi
attacks; France wins the first Nations Championship 40–34 over South Africa; measles
deaths fall to a historic low (WHO); Albania's student-led protests turn violent for
a second day; a magnitude 5.0 earthquake shakes Los Angeles.

## How it works

`render.py` (Pillow, build time only) draws the infographic into `entry.png`.
`main.py` is stdlib-only: it copies the pre-rendered `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so both graded runs write
byte-identical output. No network is used at run time.

## Verify

```sh
python3 render.py
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
sha256sum out1/entry.png out2/entry.png   # identical
```

## License

MIT — see [LICENSE](LICENSE).
