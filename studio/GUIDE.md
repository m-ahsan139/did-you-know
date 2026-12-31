# Tech in 30 Seconds: how to make an episode

1. `bash studio/setup.sh`
2. Pick a topic that is not in `studio/LOG.md`.
3. Write `studio/episodes/<slug>.py`. Read `incognito_mode.py` for the format, but design new scenes.
4. `python3 studio/episodes/<slug>.py still`, then LOOK at `/tmp/shorts/<slug>.png`.
5. `python3 studio/episodes/<slug>.py full` writes `/tmp/shorts/<slug>.mp4`.

A scene is `def s(c,u,q)`: `c` is the canvas, `u` is seconds since the scene began, `q` its timing. `when(q,'word')` gives the time a word is spoken.

## Rules
- 6 to 8 lines, 22 to 38 seconds. Line 1 is the hook: one surprising true claim, under 9 words.
- Plain, short sentences. No greeting, no "like and subscribe".
- Only settled facts, each confirmed on a reliable web source. Say "usually" where there are exceptions. No news, prices, health, money, politics, religion or real people. No hacking instructions.
- Draw between y=400 and y=1240. Captions sit at y=1375. Keep below y=1450 empty because YouTube covers it.
- Something must move in every scene. Pictures should show the idea, not repeat the words.
- Every episode must look different: new drawings and layouts, and a different palette, backdrop and voice from the last two. Good voices: am_michael, af_heart, bm_george, bf_emma, am_fenrir.
- Use only one accent colour. No logos, brand artwork, known characters or real faces.
