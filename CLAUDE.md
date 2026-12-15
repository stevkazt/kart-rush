# Kart Rush — handoff notes

Mobile-first 3D kart racer (Mario Kart style). Vanilla JS + Three.js 0.160 + cannon-es 0.20, both from
jsDelivr via the import map in `index.html`. No build step. The user plays it on an iPhone as a home-screen app **served from the Mac's LAN server** (`http://<LAN IP>:8000`), so local edits are live on the phone after a relaunch; pushing `main` deploys, so unapproved work lives on a pushed branch (see the Git section at the end).

## Run
```bash
cd kart-racer && python3 dev/serve.py 8000   # http.server + Cache-Control: no-store (plain http.server let iOS keep stale copies)
# phone (same Wi-Fi): http://<mac LAN IP>:8000   ->  ipconfig getifaddr en0
```
**Race telemetry (build 29): the best data source.** Over plain http (the LAN server), every race the user plays
is POSTed to `/telemetry` at its end (or on restart / quit after 5 s) and `serve.py` appends it to
`dev/telemetry/races.jsonl` (gitignored). One JSON per line: build, track, steering, each kart's name + AI role /
skill / grip / lineUse, result, `events` (lap, finish, box, use, hit + by/what, blocked, reset + why, rail
(player, speed loss), pause) and `samples` every second (per kart: metres raced, km/h, place, AI target % of top;
then the player's pedal). The user prefers this to headless runs ("your tests take too long and my races give
better data"): analyse their races with a short python script; only smoke-test headless. Records with `end: 'hidden'` are partial copies of a race that may also have a final record: dedupe by `at`, keeping the one with the most events. Newer events: `fps` every 5 s, `slow`, `gpulost`, `inputdrop`, `steer`, `snag`, `offroad`. Something else (a uvicorn
app) listens on 127.0.0.1:8000, so curl the LAN IP, not localhost. `serve.py` changes need a restart of it.
**Hosted (2026-10-15):** public repo `github.com/stevkazt/kart-rush`, GitHub Pages from `main` /,
live at https://stevkazt.github.io/kart-rush/. **Deploy = `git push`** (Pages rebuilds in ~1 min); bump `VERSION`
in `sw.js` first so installed phones pick up the new files. The user installs it via Safari, Share, then Add to Home Screen; over
HTTPS the service worker works, so it plays offline. All paths are relative, so it works under `/kart-rush/`.
The user plans more games: one repo per game (`stevkazt.github.io/<repo>/`), optionally a `stevkazt.github.io`
launcher repo later. The LAN server above still works for quick testing (no offline cache over plain HTTP).

## Files
- `index.html`: import map, HUD, touch controls, overlay. Everything sits inside `#app`.
- Overlay screens: `#menu-screen` (lobby), `#pick-screen`, `#hello-screen`, `#settings-screen`, `#pause-screen`, `#results-screen`;
  `showOverlay(screen)`. Details: `docs/ui.md`.
- Plans for new tracks + design lessons: `docs/track-plans.md`.
- Tracks (`CFG.tracks`: meadow, canyon, frost, tech = Harbour Run, jungle = Temple Run, mine = Deep Shaft, moon = Moon Base, spiral; lab is debug only), heights, banking, themes: `docs/tracks.md`.
- Kart bodies (`karts.js`, `KART_BODIES`, driver zone): `docs/systems.md`.
- Characters (`drivers.js`, one baked SkinnedMesh per rider, `DRIVERS` registry, 8 drivers): `docs/drivers.md`.
- Items, AI personalities, rail reset, places, sound, effects, baked kart meshes: `docs/systems.md`.
- Feedback log, race analyses, roadmap, open ideas: `docs/history.md`.
- Settings (build 28+): steering buttons/joystick, ALL SOUND, MUSIC + SOUND EFFECTS levels, SCREEN Normal/Flipped. Add options as more `.setting` blocks. On narrow screens (container < 660 px) the card becomes a label-left list (build 39).
- `style.css`: `#app` is always laid out landscape; `.rotated` turns it 90deg in portrait. Sizes use `--app-h`
  and safe-area vars `--edge-l/--edge-r`, which map to the top/bottom insets when rotated.
- `main.js` sections: 0 CONFIG (`CFG`; all tuning lives here, incl. `racers`, `grid`, `ai`, `items`) · 1 INITIALIZATION
  (renderer, world, track, karts, 1f item boxes/pads/models, state/HUD/minimap) · 2 CONTROL LISTENERS · 3 GAME FLOW
  (grid, countdown, laps, places, results, resets) · 3b AI DRIVERS · 3c ITEMS & BOOST PADS · 4 PHYSICS STEP
  (`driveKart` per kart + `applyStabilityAssist` per kart on `preStep`, which also applies boost + brake pushes)
  · 5 RENDERING LOOP (sync meshes <- bodies, camera, effects, item visuals, HUD, sound mix).
- `sound.js`: all audio, synthesised with WebAudio (no assets). `SONGS` = one race song per track id (`bpm`, `chords`, `lead`, `voice`); `sound.music('race', track.id)`. `sound.unlock()` runs on the Start tap (iOS needs a
  gesture; also sets `navigator.audioSession.type = 'playback'` so the silent switch doesn't mute it). Player engine
  + one engine voice per AI (panned, faded by distance), drift squeal, SFX one-shots, a step-sequenced chiptune
  loop during the race, and mute (Settings -> ALL SOUND, saved in localStorage).
- `manifest.webmanifest`, `sw.js`, `icons/`: PWA. **Bump `VERSION` in `sw.js` when shipping changes.**
- `dev/test.sh`: headless Chrome regression tests (see Testing).

## Hard-won gotchas (don't regress these)
1. **Static cannon bodies never refresh their AABB.** After setting position/quaternion on a mass-0
   body, call `body.updateAABB()`. Without it, the ground plane kept its unrotated bounds (z <= 0), the wheel
   raycasts missed the ground for z > 0, and the kart sank onto its chassis and got stuck forever. This
   was the user's first bug report.
2. **Engine sign is inverted** with this axle setup (`axleLocal (-1,0,0)`, forward +Z):
   `applyEngineForce(-engine)` moves the kart forward. Positive steering value = left turn.
3. `vehicle.updateWheelTransform()` (used for rendering) clears `wheel.isInContact`. To read contact state, use
   `wheel.raycastResult.hasHit`.
4. **Steering is digital (buttons).** It needs rate-limited ramping (`steerRate`/`steerReturn`), lock that
   shrinks with speed, and the stability assist. The assist must run per physics sub-step (`preStep`),
   not per frame, or the tyre forces undo it between sub-steps. Before this fix, holding RIGHT for
   0.6 s at speed spun the kart 180 degrees into a wall.
5. Drift only engages when lock is held past ~75% above 15 m/s, and it's mild. The original auto-drift on any
   hard turn caused the spin-outs.
6. iOS ignores `user-scalable=no`. Double-tap zoom and the long-press magnifier on the buttons are blocked by
   `preventDefault` on `touchstart`/`touchend` on `#controls`. Pointer Events still fire.
   Don't attach that to `#overlay`, because it would kill the Start button's click.
7. Corner radius limit is geometric: the walls sit `halfWidth + curb` (+ thickness) from the centre line, so the
   inner wall folds over itself once a corner is tighter than that (~10.6 m now). Inner widths now cap themselves (`roadWidths`), so
   corners down to ~12 m work (the hairpin). A 9 m hairpin was unplayable. The kart itself turns 8 m at 36 km/h, 17 m at 93 km/h. The track is the `CFG.track.points` Catmull-Rom loop.
8. AI pile-ups: braking hard for corners made trailing AIs rear-end the leaders. AIs now take corners with
   high `cornerGrip`, mostly just lift (brake only when 5 m/s over target), and lift when right behind a kart.
9. **cannon-es `setBrake(x)` is an impulse cap per sub-step, not a force.** `brakeForce: 600` (or even 80) locks
   the tyres at ~50 m/s^2 decel at the contact patch, below the centre of mass, and flips the kart onto its roof.
   The committed AI build already did this on any hard brake at top speed. Now braking = tiny `wheelBrake` (1.5)
   + `brakeDecel` applied to the velocity in `preStep`. Same for spin-outs. `brakeForce` is only used at standstill
   (holding karts on the grid). `coastBrake: 12` is also an impulse; it stops the kart from top speed in ~1.4 s,
   which is close to braking. Nothing uses it while driving any more: the player coasts with `playerCoast: 3`,
   AIs with `ai.coast: 4`.
10. **Boost is a centre-of-mass push** (`boostAccel` in `preStep`), not more engine force. Extra wheel torque
    popped wheelies on boost pads. Braking cancels a boost, and AIs don't brake while boosting.
11. Player rescue (build 24; user got stuck nose-in on a rail on a slope, "really difficult to back up"): GAS or
    BRAKE held while under `rescueSpeed` 2 m/s for `rescueTime` 2.5 s (not while spun out) = reset ('stuck').
    Test: nose-in with GAS -> rescued at ~2.9 s; backing out with BRAKE crawls at 2-7 km/h for ~1.5 s, then
    gets going (timer peaked 2.3 s). Auto-recovery also triggers on `up.y < 0.3` or **fewer than 3 wheels down** for 1.5 s (a kart once sat perched on
    a wall with its rear wheels in the air). Resets record `k.lastReset` (AI reason or flip/button) for debugging.
12. **Draw from `body.interpolatedPosition/Quaternion`**, never the raw pose (karts, wheels, camera, sun).
    Raw poses advance 0 or 2 fixed steps on some frames and cause hitches at a steady fps. Teleports must also
    set `previous*`/`interpolated*` (see `resetKart`). `warmUpShaders()` at boot renders every item/flame/spark
    once, so no GPU program compiles mid-race (`__r.info.programs.length` stays 12 through a race).
    The warm-up runs before item boxes are placed, so `boxMesh.frustumCulled = false` (else boxes vanished
    when close: InstancedMesh caches its bounding sphere from the first draw). Rails are one continuous
    vertex-coloured strip (per-segment boxes overlapped and z-fought, the "laggy rails"); colliders unchanged.
    The sun's shadow camera snaps to texels in light space (`lightQ`) so shadow edges don't crawl.
    Frame meter: tap the build label on the title screen (fps, frames > 33 ms, worst frame; `kartrush.perf`).
    **Anything that changes a material's shader mid-race (e.g. `transparent`) must be warmed too** (`ghostMats`, 71.5). Warm-up draws everything with culling off. Race log: `fps` every 5 s, `slow` over 50 ms.

13. **Cornering grip / rails (2026-10-16).** The assist's `maxLateralAccel` + yaw slacks, not the tyres, set how hard
    a kart corners; the auto-drift (full lock above 54 km/h) added most of it. At 22 / drift slack 0.4 the kart pulled
    ~2.8 g and took the 12 m hairpin flat. Now 14 / 0.2: full lock at top speed = ~30 m circle, ~14 m at 65 km/h, so the
    hairpin needs a brake or lift. Rails cost speed (`wallHitLoss/wallHitMax/wallScrape`, applied in
    `applyStabilityAssist` from each kart's `collide` hits). The scrape is a share of speed: a fixed 8 m/s^2 nearly
    cancelled the engine and pinned karts to the rail. AI `cornerGrip` dropped to 20-25 to match (24-30 hit the hairpin rail).
    Menu buttons fire on pointerup (`onTap`), not click: iOS dropped some synthesised clicks (START needed 2 taps).

14. **Rail seams (build 71.2).** Rails are rows of boxes: a contact normal mostly ALONG the road is the end face of the next box, not a hit (`railSnag`). Without this a glancing touch stops a kart dead. When giving the speed back, give none into the rail or karts dig in.

15. **Over a gap, the nearest sample lies (72.12).** A reset there must go back before the lip: resetting in place looped one bot ~400 times, and a kart under the landing was put past the hole. Wheels off the road in `track.airZone` are the jump, not a flip.

16. **Only the chase camera eases `speedFx` and the FOV (72.16).** Another camera (podium, shots) must clear them itself, or a boosted finish stays blurred. Scripted cameras: near race speed, position and aim on smooth curves; stepping the aim between samples and 82 m/s read as "laggy" at a steady 60 fps.

17. **A rail seam is still a wall (78.14).** `railSnag` gives the speed back, so it needs the same climb cap as a real rail hit: without it a kart nosing into a box at the end of Harbour's Alley went 11 m up (22 m/s reproduced, 8.8 m high). `snag` events followed by a `flip up=1.00 wheels=0` reset with a large `h` are the sign.

## Testing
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


## Open items (details in docs/history.md)
- **Build 79 is pushed and live (2026-11-11). The user is stopping work on this game** ('not that fun to play for me but I wanted to see how far I could get with an html game'). Before sharing it publicly: items renamed and redrawn away from Mario Kart's, gore and the age question removed (docs/systems.md, top). Not changed: no licence file, only tested on one iPhone.
- **The opening shots are off (`CFG.introShots`, 78.13).** User: 'a good idea but it is bad executed and we can work on that later'. Each track's `intro` is kept; rework them when asked.
- **NEWEST, START HERE: Harbour's Alley, Temple Run's first real fork, obstacles (build 78.15, uncommitted, NOT pushed; 78.15 fixed a bullet falling off the end of a cut; the public site is build 78; docs/tracks.md 'Forks and obstacles').** Owed by the user: phone verdicts on all three, and whether more tracks should get forks or obstacles. One cut per track is still the limit. AIs hit the Deep Shaft cart about 4 times a race.
- **NEWEST, START HERE: Moon Base and Deep Shaft's new song (build 78, pushed and live, `sw.js` v78; docs/tracks.md 'Moon Base').** The user tried the normal jumps and asked to push. Watch: all 8 AI resets in 4 bot races at 77.8 were on the Rim (idx 849-1006), player bot none; not looked into. User: low-gravity hops felt 'floaty in a bad way', so they are now normal jumps; the dust trail is 'worth' it and long enough; Moon Base's song 'did not bother me' (not much of a verdict); Deep Shaft's new song is 'ok'. Grand Prix is 7 races with Moon Base last. Test Lab is only in the debug menu. Moon Base's `fps` in the user's races: 59.6-59.9.
- **Build 77 (`sw.js` v77) contained:**
  - **Home screen landing fix: approved by the user.** `idleFps` is measured once per launch, first thing in main.js under the first loading splash (docs/history.md '76.5-76.8'). No 76.8+ race has been logged yet: check `idleFps` reads properly in the next one (60, or 30 in Low Power Mode).
  - **Canyon's new song (Texas boogie in A major): the user says it's better. Frost's frozen stream (docs/tracks.md 'Shortcuts'): worth taking but too short; the user said to leave it as is on this track, so make later shortcuts longer.**
  - **Grand Prix (76.9, user's choice; Moon Base added 77.7): 7 races, Green Valley, Canyon, Frost, Harbour, Temple Run, Deep Shaft, Moon Base; Spiral Run is out of it but still in Single Race.** The saved best place carries over from the old 5-race cup. Driver tiles now show names.
  - **No triangle limit (user, 76.9): 'nothing tells if we need a limit on that yet'.** The old ~320k was only where the 72.11 trimming landed. The phone held 59.9 fps at 403k on Frost (76.4) and 59.8 at 430k on Canyon (75.7). Logged `fps` is the real check; `cost` only catches sudden jumps. Limits of the evidence: capped at 60, single races, one iPhone.
- **NEWEST, START HERE: custom kart bodies, all 8 built (build 76, pushed and live; docs/systems.md 'Kart bodies'). The user chose: drivers and cars stay freely mixable, looks only; 'don't worry too much about tails'. The user: 'they look pretty good so far', complaints may come later. Canyon's worst spot is now 319k triangles (306k before). Next if wanted: Wheels tab.**
- **NEWEST, START HERE: build 75 is pushed and live: Deep Shaft (the mine) and the rebuilt menus (docs/ui.md 'Before the race', docs/tracks.md). Always check menus upright AND sideways (`dev/test.sh ui`, `viewswitch`). The user approved the sideways home and the no-fade tunnels; **they don't like Deep Shaft's song.** The player bot flips on Deep Shaft now and then (3 in 8 races, not located): look if the user reports it.** Then **docs/track-plans.md** = plans for new tracks (mine, moon base), alternative paths, design lessons, open checks, and the two answers owed by the user. Then docs/history.md 'First phone feedback on the night's builds'.
- **Then: docs/history.md 'The night of 2026-11-02'** (what was built unattended, what to check on the phone) and 'Where things stand'. **State at the end of that night (build 72.13, committed locally, NOT pushed; sw.js still v72):** six tracks, each with its own signature corner and song (table in docs/tracks.md), opening shots, podium, Grand Prix, debug tools off on the hosted copy. The phone has since played it: about 60 fps on the five tracks logged, `idleFps` 60. In race logs read `idleFps`, the `intro` event, and `js`, `pr` in `fps` events. **Scenery must stay cheap: batch it with `propBatch` and check `dev/test.sh cost`; the user wants landmarks, not more trees.**
- **State 2026-10-18 (builds 70.1-70.20, HEAD 583ce94, UNCOMMITTED, nothing pushed since 70):** green-shell self-hit fix (bots aim like the player + a wall check, 70.4), no post-hit ghost after a banana (70.5), debug shape tracks incl. **Spiral Run** with road gaps, red pads, bank runs and a centre piece (70.2-70.20; see docs/tracks.md 'Debug shape-test tracks and track features' and history.md). The star-at-start question was answered (luck + grid bots take row 1): keep as is. Difficulty work paused (next: stronger player catch-up; leading-player blue-shell protection needs the user's OK).
- **Version label (user 2026-10-17):** the title screen shows `build <VERSION_N>` (main.js). Main number = sw.js VERSION; **bump the sub-build (`64.1` -> `64.2`...) with every change you make**, so the user can confirm which version their phone runs. Race logs carry it too.
- **Hit motions all approved (2026-10-17, build 65.5, uncommitted):** bomb ejects the driver, `bombFire` explosion; see history.md. Bones/burn/skeleton gore and the age banner still owed.
- **State 2026-10-17 (build 65, VERSION v65):** vertical is the default view; vertical menus, track preview, green-shell aim done (history.md 'Builds 64.40-65'); committed and pushed. Menus need phone feedback.
- **Wall stalls on the canyon:** the rail-seam fix (gotcha 14) cut them in bot races (8/27 -> 2/31 rail contacts); confirm with `railpost` events in real canyon races. Taller walls are ruled out. The user tests on the phone: run headless physics only when it's asked for or the change touches physics, and always muted.
- Next options: check the mushroom-at-wall trick on the Test Lab; the user's own buttons races; rail/steering options.
- Builds 37-39 are committed locally (HEAD cd8f031), **not pushed**, and not all phone-tested: 8 characters, Hex trickster AI, in-game keyboard, screen flip, settings fix, Rex (veteran look: only the visor flicker kept, scars removed on request), Pip chibi, Koda goggles.
- Analyse the user's next 4-5 real races (checklist: "What to check" in history.md); watch ghost-on events, boxes per race, hits on the player.
- Ideas awaiting the user's pick: throw items forwards/backwards, remove side rails, personalities that change (track specialists, rivalry, cup), bully items, landing after the canyon jump.
- Keep the user's feedback rules: don't retune steering; AI personalities fixed per name; drivers are looks only for the player; only approved work goes to `main` (pushing it deploys).

## Git: always synced with GitHub
- Commit after every verified change and push right after: nothing should exist only on this Mac at the end of a session (no unpushed commits, no forgotten uncommitted work).
- Push your work to your own branch (e.g. `wip/<topic>`), never to `main`. It reaches `main` only through a pull request that the user merges (see "Pull requests" below). Where `main` deploys a live site, this is what keeps unapproved work off it.
- Never commit secrets (.env, keys, tokens, passwords, credentials): check `git status` and the diff before each commit and keep them in `.gitignore`.
- Never force-push or rewrite `main` without the user's explicit OK.
- If the repo has no GitHub remote, say so and ask before creating one (private by default).

## Pull requests (always)
- Never push to `main` and never merge anything yourself. Work on your own branch and open a pull request into `main`.
- The user (Johann) reviews and merges every PR by hand from the GitHub app.
- Write the PR title and description in plain, non-technical English that he can read and approve quickly. Keep it short and cover:
  - What changed and why, in a few sentences.
  - How to check it (what to open, tap or try).
  - Anything risky or that needs his action, such as a deploy, a setting or a data change. Write "Nothing" if there is none.

## Model choice
Pick the model for the task so tokens last the week.
- Default to Sonnet for everyday work: small fixes, UI tweaks, copy changes, PR conflicts, checks, docs.
- Opus only for big jobs: architecture, data model or migration design, hard multi-file debugging, large redesigns. If a task looks like that, say so at the start so I can switch with `/model`.
- Use Haiku subagents for searching and reading files; don't reread the whole repo when a targeted search will do.
- Long sessions cost more per turn, so:
  - Same job, soon after: continue that session.
  - New job, or an hour later: start a fresh session, or `/clear` in the same one.
  - Session getting long: `/compact`, or start fresh with a short note of where it stands.
