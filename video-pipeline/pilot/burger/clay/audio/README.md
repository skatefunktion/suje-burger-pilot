# Review soundtrack provenance

**Lovely Piano Song — Rafael Krux**, originally published on FreePD under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
Commercial use, editing, synchronization and redistribution are permitted without
required attribution. Suggested courtesy credit: “Lovely Piano Song” by
Rafael Krux, via FreePD (CC0 1.0).

The owner selected **piano option A** over the acoustic-guitar comparison. This
calm solo-piano recording replaces the earlier jaunty ukulele/whistling track;
the selected piano recording remains unchanged in later sound-effect revisions.

The [archived original catalog](https://web.archive.org/web/20250219215824/https://freepd.com/romantic.php)
identifies the track and composer and permits commercial and non-commercial use.
Its header states “100% Free Music - Creative Commons 0”, and the track entry
says “Written by Rafael Krux” and permits commercial and non-commercial use.
FreePD has closed, so the complete 95.787-second, 320kbps MP3 was obtained from
the [public FreePD mirror](https://a.ocv.me/pub/stuff/music/freepd/romantic/Lovely%20Piano%20Song.mp3),
whose [preserved license statement](https://a.ocv.me/pub/stuff/music/freepd/README.md)
reads: “This music is all licensed CC0 1.0 Universal Public Domain Dedication.”
The [independent catalog](https://creazilla.com/media/audio/7957042/lovely-piano-song)
also identifies the title, Rafael Krux and FreePD as the source. The archived
original publisher's CC0 statement, not the independent listing, is the license
evidence.

`provenance.json` records the exact download, catalog and license URLs, retrieval
date and SHA-256. The renderer checks the bundled file's hash before use and
requires no download or online account. It uses the first 72 seconds without
repeating the track, adds a short entry ramp and fades over 65–72s.

All scene effects **except the cow** are original synthesis: burger separation,
wind, tractor/truck/grinder motors, bee, portion drops, press strokes, layer
landings, leaves, clock, oven/shop bells, chopping, frying and a bite. They are generated
deterministically by `../soundtrack.py` from oscillators and seeded noise. Portion
drop and press impacts are triggered by actual visual-state changes from
`press_items`, so a timing change cannot silently leave the impact behind.
Layer impacts use the same `ASSEMBLY` landing frames as the picture. The bee hum
runs only during its visible flight (frames 463–528), with matching stereo travel.
The synthetic milk-pouring/rattling effect was removed at the owner's request.

`cow-moo.wav` is one complete four-second cow call, excerpted from
[Felix Blume - Cows Mooing 1 min, normalized by qubodup](https://freesound.org/people/qubodup/sounds/181955/).
That sound's publisher page explicitly links **Creative Commons 0** and the
[original Félix Blume recording](https://freesound.org/people/felix.blume/sounds/117795/).
The excerpt is filtered/denoised and faded, not pitch-shifted. Exact source and
download URLs, retrieval date, edit settings, download/derived-file checksums and
license evidence are in `effects-provenance.json`. The renderer verifies the
bundled WAV's checksum, license, sample rate, bit depth and channel count.
No source-film music or external generative audio model is used in the mix.

Generated stems and `soundtrack-review.json` stay in the render-work directory.
The stereo 48kHz mix targets −17 LUFS and a −1.5 dBTP ceiling before AAC encoding.
