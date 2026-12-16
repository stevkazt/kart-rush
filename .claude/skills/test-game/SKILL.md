---
name: test-game
description: Headless tests, screenshots and race telemetry for Kart Rush (dev/test.sh, dev/shot.sh). Use when testing a change, taking screenshots or analysing races.
---

# Testing
```bash
dev/test.sh autopilot 80        # full race with button-style autopilot; prints lap log + STUCK events
dev/test.sh tap 0.25 0.6 1.0    # hold RIGHT on open grass at top speed; heading/slip/yaw per hold time
dev/test.sh eval '<js expr>'    # print a page expression ~1 s after GO, e.g. '__karts.map(k=>k.place)'
dev/test.sh trace probe.js 40   # autopilot race + your probe script pushing lines to __log (test.sh waits for Chrome's port: it once took > 2 s)
dev/test.sh shots 300,860:3     # screenshots with the player parked at sample idx[:lane]
dev/test.sh profile 8           # CPU profile, drawing off
dev/test.sh cost                # draw calls + triangles at 10 spots round the lap (TRACK=...); watch for sudden jumps only: there is no triangle limit (see Open items); logged `fps` on the phone is the real check
dev/test.sh cine                # screenshots of the opening shots and the podium (the opening shots are off: set `CFG.introShots` true first)
dev/test.sh introcost           # draw calls + triangles while the opening shots run (same)
dev/test.sh menuland            # frames with no draw while the kart lands on the home screen (boot + after a race), splash page states, idleFps
OUT_DIR=x dev/test.sh viewswitch 390x680  # upright -> Settings -> Sideways -> back on the phone's Safari size: fails if the 3D scene can't draw
OUT_DIR=x dev/test.sh ui 390x797:vertical  # every screen outside the race, upright (or `ui 390x797` = the phone's turned layout): buttons under 44 px, scrolling, off-screen, plus real taps through the menus
dev/test.sh cup                 # the whole Grand Prix with races ended on the spot: tables, points, errors
`shots` also takes cam@x/y/z/lx/ly/lz (a free camera, for aerial views)
OUT_DIR=x dev/test.sh film 600  # bomb hit on the player, gore on (gore is out of the game since 79; only this test turns it on), vertical 390x844: fake clock, 1 PNG + 1 film.jsonl row per 1/30 s (camera, slow-mo, eject, eyes, lens, blood)
python3 dev/film-report.py <dir> # fixed checks on that film (eye/skeleton on screen, phase times, landing spot, camera) + contact sheets <dir>/sheets
TRACK=canyon dev/test.sh ...    # any mode on another track
dev/sim/run.sh <dir> canyon:vertical:4 canyon:skilled:3  # accelerated bot races + summary (see the script); compare builds on the SAME race mix: single races vary a lot
```
All test Chrome runs with `--mute-audio` (the user plays music meanwhile); keep it that way in any new script. Run shell scripts with bash: `set -- $x` and some substitutions break under zsh. Headless Chrome draws in software (5-10 fps), so the game runs in slow motion; for physics runs put
`__r.render = () => {}` in a trace probe (runs about real time). `__loadTrack`, `__resetKart`, `__snap` are
exposed too.
`test.sh` also exposes `__r` (renderer: `__r.info.render.calls`) and `__snd` (sound; `__snd.context.state`), and runs
Chrome with autoplay allowed so the audio code is exercised. The autopilot never fires items, so with items on it
no longer reliably wins. To have it fire items, add `if (__k.item && __k.itemRoll <= 0) __in.item = true` in a
trace probe. Spin-outs record `k.hitBy` ("red from Mako").
Baselines (2026-10-16, drawing off via a probe): meadow laps ~33-37 s, canyon ~44-51 s, 3-lap races on both
with 0 AI resets/flips in clean runs (items occasionally cause a watchdog reset). Probes used are simple
`setInterval` scripts logging to `__log` (airtime per kart, resets with `k.lastReset`, place changes, wheel
contacts); write new ones as needed. Older note: autopilot laps of about 21–23 s with 0 STUCK events. The autopilot log lists every kart each
5 s (place, lap/idx, speed, AI `resets=`). With AIs, the autopilot finishes 1st by ~2 s; the whole field
finishes within ~10 s, with 0 AI resets in a clean run. `tap 0.6` gives about 35 degrees at
release, slip under 2 degrees, and 95 km/h kept (before the 2026-10-16 grip cut; now 0.25 s = 9 deg, 0.6 s = 25 deg, 1.0 s = 51 deg). `dev/test.sh` injects debug globals (`__k` kart, `__s` state,
`__t` track, `__w` world, `__in` input) into a temp copy by replacing the `// ---------- Boot ----------` marker
line in `main.js` (also `__karts`, `__useItem`, `__spinOut`, `__shells`: give `__k.item = 'blue'; __k.itemRoll = 0`
then `__useItem(__k)`). Keep that line. `test.sh` refuses to run if port 8765 is already taken:
an orphaned test server once served a stale copy and made every test lie. The page can't be tested on a real phone from here: ask the user to
check touch and feel.

**Screenshots (user 2026-10-17):** whenever visuals are needed, save them with `dev/shot.sh` (same args as
`dev/test.sh shots|studio`): into gitignored `dev/shots/`, named `b<build>-<commit>[+dirty]-<view>.png`
(build from `sw.js` VERSION), so before/after sets stay comparable. `ITEMS=1` parks items in `shots` views.

## Race telemetry

**Race telemetry (build 29): the best data source.** Over plain http (the LAN server), every race the user plays
is POSTed to `/telemetry` at its end (or on restart / quit after 5 s) and `serve.py` appends it to
`dev/telemetry/races.jsonl` (gitignored). One JSON per line: build, track, steering, each kart's name + AI role /
skill / grip / lineUse, result, `events` (lap, finish, box, use, hit + by/what, blocked, reset + why, rail
(player, speed loss), pause) and `samples` every second (per kart: metres raced, km/h, place, AI target % of top;
then the player's pedal). The user prefers this to headless runs ("your tests take too long and my races give
better data"): analyse their races with a short python script; only smoke-test headless. Records with `end: 'hidden'` are partial copies of a race that may also have a final record: dedupe by `at`, keeping the one with the most events. Newer events: `fps` every 5 s, `slow`, `gpulost`, `inputdrop`, `steer`, `snag`, `offroad`. Something else (a uvicorn
app) listens on 127.0.0.1:8000, so curl the LAN IP, not localhost. `serve.py` changes need a restart of it.
