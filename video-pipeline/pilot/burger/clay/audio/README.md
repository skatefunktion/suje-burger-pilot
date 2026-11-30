# Review soundtrack provenance

**Happy Whistling Ukulele — Rafael Krux**, originally published on FreePD under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
Commercial use, editing, synchronization and redistribution are permitted without
required attribution. Suggested courtesy credit: “Happy Whistling Ukulele” by
Rafael Krux, via FreePD (CC0 1.0).

The [archived original catalog](https://web.archive.org/web/20250228145011/https://freepd.com/upbeat.php)
identifies the track and composer and permits commercial and non-commercial use.
FreePD has closed, so the complete 123.2181-second, 320kbps MP3 was obtained from
the [public FreePD mirror](https://a.ocv.me/pub/stuff/music/freepd/upbeat/Happy%20Whistling%20Ukulele.mp3),
whose [preserved license statement](https://a.ocv.me/pub/stuff/music/freepd/README.md)
reads: “This music is all licensed CC0 1.0 Universal Public Domain Dedication.”
The [independent catalog](https://uncommonear.com/t/fp-8217057a8f/happy-whistling-ukulele-by-rafael-krux)
also identifies this composition as CC0. Its audio player is only a 30-second
preview and is **not** the bundled file.

`provenance.json` records the exact download, catalog and license URLs, retrieval
date and SHA-256. The renderer checks the bundled file's hash before use and
requires no download or online account. It uses the first 72 seconds without
repeating the track, adds a short entry ramp and fades over 65–72s.

All scene effects are **original synthesis**, not sampled third-party recordings:
wind, tractor/truck/grinder motors, milk pour, bee, portion drops, press strokes,
leaves, clock, oven/shop bells, chopping, frying and a bite. They are generated
deterministically by `../soundtrack.py` from oscillators and seeded noise. Portion
drop and press impacts are triggered by actual visual-state changes from
`press_items`, so a timing change cannot silently leave the impact behind.
No source-film music, stock sound library or external model is used in the mix.

Generated stems and `soundtrack-review.json` stay in the render-work directory.
The stereo 48kHz mix targets −17 LUFS and a −1.5 dBTP ceiling before AAC encoding.
