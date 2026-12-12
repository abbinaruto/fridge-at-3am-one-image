# One Image: The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/abbinaruto/fridge-at-3am-one-image/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/abbinaruto/fridge-at-3am-one-image/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One 1024×1024 PNG of a fridge's secret 3 a.m. night life, drawn from code by `main.py` (Python 3.13, standard library only, no network, no downloads) and written to `/output/entry.png`. Inside the glowing open fridge, under a wall clock stopped at three: the milk stands guard in sunglasses with a carrot spear, the cake with a slice missing looks anywhere but at you, the leftovers hold a meeting around a pickle-jar table (the broccoli brought a party hat), and the pickles play poker for bottle-cap chips while the ketchup deals. A "NO HUMANS" sign hangs on the door. The drawing is a tiny hand-written rasteriser — rects, ellipses, polygons, thick lines, a 5×7 bitmap font — plus a zlib PNG encoder, fully deterministic. The program self-checks the gate (whole PNG, 1024×1024, at most 1 MiB) before writing.

## Run it

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```
