# Daily Cricket: how to make the 4 daily Shorts

Channel: Wolverine X. Every day: 3 cricket news Shorts and 1 upcoming schedule Short.

1. `bash studio/setup.sh`
2. Read `studio/LOG.md` so no story is repeated.
3. Find the news (see below) and confirm every fact.
4. Write 4 episodes, `studio/episodes/dYYYY_MM_DD_<slug>.py`. Copy the shape of the `d2027_01_01_*` files, but design scenes that fit the new story.
5. For each: `python3 studio/episodes/<file>.py still`, then LOOK at `/tmp/shorts/<file>.png`. Fix anything that overlaps, is cut off or is wrong.
6. `python3 studio/episodes/<file>.py full` writes the MP4 (two at a time at most).
7. `bash studio/host.sh /tmp/shorts/<the 4 files>.mp4` prints 4 links.
8. Upload each link to YouTube. Then add them to `studio/LOG.md`, commit the episodes and the log, and push to the `shorts` branch.

## Choosing the 3 news stories
- The biggest things from the last 24 hours: finishes in big leagues (BBL, PSL, IPL, SA20 and so on), internationals, records, squads, and who was bought, retained, released or traded.
- Pakistan stories first when they are equally big. Three different stories, not three from one match.
- Scores come from the sports data tool (league "cricket"; `game_stats` gives wickets and overs). Everything else needs a reliable page that was actually opened. If sources disagree or a page will not open, leave that fact out.
- If there are not 3 real new stories, make fewer. Never invent or pad.
- No betting or odds, no gossip, no politics, no injury guesses.

## The schedule Short
- 4 to 6 of the biggest matches in the next 4 or 5 days, in Pakistan time, each time taken from the data tool.

## Style
- 6 to 8 lines, 22 to 38 seconds. Line 1 is the hook, under 12 words. Plain short sentences. No greeting.
- Say dates ("on January 2"), not "today", because people watch later.
- Draw between y=400 and y=1240. Captions sit at y=1375. Keep below y=1450 empty because YouTube covers it.
- Something moves in every scene. `engine.py` has text, boxes and timing; `cricket.py` has ball, stumps, bat, player, shirt, scoreboard, calendar, fixture card and the stadium backdrop. Add new drawings there when useful.
- The 4 videos of one day use 4 different palettes, backdrops and voices. Good voices: am_michael, af_heart, bm_george, bf_emma, am_fenrir.
- One accent colour each, never rainbow colours. No logos, team badges, real faces, photos or match footage.
- Write "South Africa's A team", not "South Africa A", so the voice says it properly.

## Uploading
- Windsor YouTube connector, account 305832, public, not made for kids, category 17 (Sports), language en.
- Windsor's free plan allows 1 YouTube upload a day (it resets at 1 pm Pakistan time). Upload the biggest story there.
- Upload the other 3 with Zapier's YouTube `upload_video` action, if a YouTube account is connected there. Check the channel is Wolverine X first.
- If Zapier has no YouTube account, do not look for another way round: send the 3 files to the owner with SendUserFile, each with its title and description.
- Title under 70 characters, true to the story. Description: one or two sentences plus #Shorts #cricket and 2 or 3 fitting tags.
- Check the upload history first: never upload the same story twice, and never more than 4 in one day.
