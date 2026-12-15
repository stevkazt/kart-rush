# Kart Rush: history, race analyses, roadmap

Moved out of CLAUDE.md (2026-10-17). User feedback, per-build notes, analysed races (hit tables, item distribution), plans and ideas awaiting a pick.

## User feedback so far
- Physics stuck bug: fixed. Wants landscape only (done), buttons instead of a joystick (done; the joystick came back
  as an option in Settings, build 28), PWA (done).
- Steering: "feels slow but much better, let's leave it like that for now". Don't retune unless asked.
- Wants it to feel like a finished game rather than a demo.
- 2026-10-16: new menu/results screens "look good"; player coasting + slide GAS->ITEM "really improved the game
  experience". Plays with rotation unlocked (real landscape), which avoids the iOS portrait strip.
- 2026-10-16 (late): lap counter under the minimap: good. Canyon Run: jump "very realistic", canyon walls and
  theme "perfect", 60 fps on the phone; bumps should feel bumpy (keep); banking "not that relevant" (small grip
  bonus added). New engine sound "much better, not too present" (will say if it annoys again). Steady place
  indicator: good. Asked for auto-rescue when stuck (build 24, 2.5 s): judge after real use.
- 2026-10-16 (night): asked for more power-ups incl. a pure shield "so the chances balance out for every player";
  got shield, star, triple mushroom, blue shell, bullet + per-place odds (build 25). New bubble "awesome". Slide
  steering across both arrows: "bad idea" (reverted in build 27; don't retry without a new design). Instead asked
  for a settings menu with buttons or a normal joystick (build 28): judge the joystick after real use.
- 2026-10-17 (build 29): canyon was "too dark", forced the eyes: now a golden afternoon (sun ~50 deg, blue sky,
  dusty grey road, pale rails): "much better". Item boxes "barely there": 1.5 m, self-lit, bold "?" texture. A rainbow
  glow sphere around them was rejected ("take that off"); the box is "too shiny for the style" but keep it (may move
  the game toward that style). Engine annoying again: softer tone (1/k^2 harmonics, sine tremolo, lower lowpass)
  was enough; Settings got the usual MUSIC + SOUND EFFECTS levels (Off/Low/Mid/Full; effects cover engines) instead
  of an engine slider. Plays with the joystick now. Asked whether portrait could work: not as is (narrow view,
  crowded HUD); a medium job if wanted.

## Roadmap (agreed with the user)
**Done (2026-10-15): AI opponents:** 5 AI karts, staggered grid (player starts last), position HUD, results
table, rubber-banding. AI pace knobs if ever needed: `CFG.ai.skill`, `cornerGrip`, `rubberMin/rubberMax/rubberBand`.

**Done and deployed (2026-10-15, sw v4):**
- Perf: baked kart meshes (stutter when karts were close). Sound (sound.js). Items + boost pads + AI item use.
- Physics fixes: brake/spin flips (gotcha 9), boost wheelies (10), perched-kart recovery (11).
- User feedback before this: "it does stutter when the cars are near me"; difficulty: "I always end 1st... keep it
  like is while we add extra functionality that could make it harder". So AI pace is unchanged; items are the lever.
  With items, an autopilot that never dodges finishes anywhere from 1st (by ~1–5 s) to 5th.

**Done 2026-10-16 (local commits 3f17746..62385b3, NOT pushed; GitHub Pages still has the 6109dca diagnostic build):**
menus + results screen, pause, coasting + slide GAS->ITEM, smooth rendering (interpolation, shader warm-up,
continuous rails, shadow snapping), WRONG WAY, lap splits, rocket start, smoke/skids/dust/hit effects, title
music, wider road, racing-line AI with personalities. The user plays with rotation unlocked (real landscape).

**Done 2026-10-16 (local commit 7d561a6, build 18, NOT pushed):** variable road width + new 852 m track with a
12 m hairpin (`dev/track-check.py`), grip cut + rails cost speed (gotcha 13), START fires on pointerup.
User: hairpin "feels more realistic now". AI pace after the grip cut looked weak in one race, but the user then
ended last after item hits: they judged it fine (variance comes from items), no change needed.
Lane changes at top speed after the cut (0.25 s tap 14 -> 9 deg): user says "feels ok... hard but normal at high
speeds". Keep. Nothing open before expansion.

**Builds 20-24 (2026-10-16, committed locally, NOT pushed; GitHub Pages still has the 6109dca diagnostic
build; `git status -sb` shows how far ahead of origin):** build 24 = player auto-rescue (gotcha 11). Canyon Run (hills, bridge, jump, crest,
banking, desert theme with life), track picker, per-track records. User asked for it as the physics test bed
for future tracks. Phone feedback: jump "feels very realistic"; canyon walls and theme "perfect"; 60 fps
(meter's worst-frame stat showed 20 once, not noticed); banked turns "don't help" (expected: the stability
assist caps cornering at `maxLateralAccel` whatever the bank); driving consistent except on the bumps
(likely: the assist only runs with all 4 wheels down); the user said bumps should feel that way: keep.
Build 21: banks now add g * tan(bank) to the assist's grip limit when steering into them (12 deg: 14 -> ~18
m/s^2; AI corner speeds too); user OK'd it as a quick tweak, "not that relevant". Fixed the kart turning ~9 deg
left during the canyon countdown: karts on the grid are pinned (`k.held` in applyStabilityAssist) instead of
held by `brakeForce` 600, whose left/right impulses fought on the grid's 0.1-0.2% slope (meadow: flat, no load).

**Builds 25-28 (2026-10-16, committed locally, NOT pushed; build 27 = slide steering reverted, build 28 =
Settings screen with buttons / joystick steering; joystick not tried on the phone yet):** shield, star, triple mushroom, blue shell, bullet (see Items).
Build 26: real-looking shield bubble (user: "awesome"). Tried and reverted: steering as one slide pad over both
arrows (finger side of the midpoint = direction, so you change direction without lifting). User: "a bad idea, now
it keeps steering either way all the time" (any touch on the pad, even the gap, steered). Keep two separate hold
buttons (`bindHold`). Phone-tested items: no complaints yet; open questions are item strength / odds balance.
Watch: canyon post-jump flips with the faster items (2 in 7 headless races); balance of the odds.

**Build 29 (2026-10-17, committed locally, NOT pushed):** brighter canyon, bigger item boxes, softer engine,
music / effects volume, race telemetry, rubber band removed, rail reset, AI personalities + racecraft. All
phone-tested and liked.

**Build 30 (2026-10-17, committed locally, NOT pushed):**
- **Respawn ghost** (user asked): `CFG.kart.ghostTime` 2 s after any reset in a race. `setGhost` drops
  `KART_GROUP` from the body's `collisionFilterMask` (walls/road still collide), `spinOut` ignores ghosts, the
  kart flickers see-through (render: `k.alpha`). Solid again only when no kart is within 3.2 m. Tested headless.
- **Mako's bully items** (user picked 1 + 3, NOT red shells hunting the player: "too much"): `itemOdds`
  multipliers in his style (weapons up, shield/speed items down) used by `rollItem(place, k)`; `trap`: holding a
  banana with a corner (`trapCorner`, radius < 45 m) ahead he moves onto the racing line and drops it there.
  Not yet checked in the user's race data (count banana hits by Mako on the player / others).
- **Frost Peak** (`tracks.frost`, theme `snow`, user: "keep it day or well lit, the eyes strain thing"): 932 m.
  Start straight by a frozen lake, banked left sweeper (162), climbing S-bends in pines (237, 263), 13 m hairpin
  at the top (361, y 10.5), ridge, downhill with a crest (600), ice across the lake (`ice: [[712, 905]]`, gentle
  S, tightest ~32 m), back to the line. Soft blue-white snow (not pure white), sun 1.9, mid-grey road, red/white
  rails, blue/white curbs, pale blue ice road. Pines, snow-capped rocks, snowmen, far peaks, light snowfall (450
  points round the camera). Ice = `track.ice[i]` 0..1 (8 m soft edges): x `kart.iceGrip` 0.65 on tyre
  frictionSlip (all 4 wheels, set every step) and on the assist's `maxLateralAccel`; AIs scale `cornerGrip` the
  same. Headless: full race, 0 resets for every kart, laps 32-38 s. Screenshots looked right. NOT tried on the
  phone yet: ask about ice feel (iceGrip), brightness/glare, snowfall, lake width.
- Refactor for it: `makeTerrain(data, shape, colorAt)` (height field, from the desert; shape may return a 4th
  value = rise, the lake uses -0.3), `makeSky(horizon, mid, top, glow)`, `buildChevrons(data)`. Canyon
  screenshot identical after the refactor.

**User's races on build 29 (personalities):** 4th, 3rd, 6th: competitive now; winners vary (Luna twice on the
canyon, Rex on the meadow). Mako hit the user 3x in one race (bully works). The user's big losses are rail hits
while fighting for places (25-32% speed, once a manual reset); user: "I get nervous when they are winning and
I lose control" (normal; offered more forgiving rails, not wanted for now).

**PLAN: personalities that change, but not randomly (user 2026-10-17: rotating roles "sounds good but I don't
think doing it randomly is the way to go"). The user hasn't picked yet: show the options and ask first.**
Each driver keeps their fixed character and name (looks will match it later); what changes is their *form*.
1. **Track specialists** (recommended first, small): `CFG.tracks[id].form = { Luna: {skill: +0.03, cornerGrip:
   +1}, ... }` applied in `newAI` on top of `CFG.ai.styles`. Each driver has a home track, e.g. Luna the canyon,
   Rex the meadow, Bolt Frost Peak (wild on ice fits him), Pip/Mako steady elsewhere. Show it on the track picker
   ("Specialist: Luna") so it's a known fact, not a surprise. Telemetry: add the form to `race.karts`.
2. **Rivalry from results** (next): keep the last ~5 results per device in localStorage (`kartrush.history`:
   track, places by name). The driver who has beaten the player most recently (or most often) becomes the
   **rival** for the next race: aggression toward the player (shells, defending against them, banana traps on
   their line) plus a small pace edge (+1-2%). Shown before the race ("Rival: Rex") and on the results screen.
   Beating the rival clears it. A clear story: "Rex beat me twice, now he's after me".
3. **Championship / cup** (later, bigger): 3-4 races in a row across the tracks, points (10/8/6/4/2/1),
   standings between races; form shifts with the standings (leader cautious-but-fast, bottom drivers desperate:
   more aggression, more mistakes). Would sit on top of 1 + 2.
Suggested order: 1, then 2 after the user plays a few races with 1; 3 only if the user wants a cup mode.

**Build 35 (2026-10-17, NOT committed yet):** Luna (see Drivers). Items again: build 34's 2x was "too big and
low definition" with the smaller kart: `modelScale` green/red 1.4, banana 1.3, blue 1.25, mushroom 1.15; smooth
shading (`flatShading = false`) + 24-28 segment domes, torus rims; `hitRadius` 1.5, `bananaRadius` 1.3 (between
the old and build 34), banana drops 2.5 m behind, shell-vs-banana 1.26 m.

**Hits on the player (user asked 2026-10-17, "I think I am not being hit so often"; races 16-23):**
| builds | races | hits / race | dodgeable (red, green, banana, bullet) / race | blue | time in 1st |
|---|---|---|---|---|---|
| b33 (16, 17, 18, 20) | 4 | 3.0 | 3.0 (9 of 12 were red shells) | 0 | 0-13% |
| b34 (21, 22, 23) | 3 | 2.3 | 1.3 (2 red, 1 banana, 1 red) | 3 | 16-30% |
AI shells thrown per race barely changed (~11 vs ~11); share of AI red/green shells that hit the player 9/43
(21%) -> 2/33 (6%). Likely: the higher camera lets the user see and dodge them, and they lead more (blue shells
now hit them in 1st). Small sample (3 races) and build 34 also grew the hit radius, so it isn't the items
being easier to dodge. Blue in race 22 hit them in 3rd (blast radius 5 m near the leader, or 1 s sample lag).
Keep watching with the build 35 item sizes.

**Build 36 (2026-10-17, builds 34-36 committed locally as d7cb604, NOT pushed; user: "execute those changes that need no extra data"):**
- **Finished karts are immune** to every item (`spinOut` returns false when `k.finished`; shell + banana hit
  checks skip them too). Fixes the red shell hitting Luna 11 s after she finished.
- **Red shells never hit their owner** (Bolt hit by his own); a green bouncing back still can (Mario Kart).
- **Box rows:** meadow [95, 241, 450, 670], canyon [230, 405, 760, 1010, 1185] (longest track: 5 rows), frost
  [60, 298, 420, 760]; new rows on straight, flat spots away from pads, jumps and crests (radius > 300 m).
  `boxRespawn` 3 -> 2 s. Karts holding an item still smash boxes (unchanged, Mario Kart style).
- **No shields in 5th / 6th** (`CFG.items.odds`): their weight went to mushroom (+3) and triple (+2).
- **Banana = a peel** (user: the old one "looks like it was inserted on pavement"): upright cream stub + stem,
  three flat yellow flaps splayed on the road with brown tips (`sweep` now exported from drivers.js).
- **Telemetry:** `ghost` events (`on` true/false, any kart: chase the respawn ghost bug) and `boxmiss` for the
  player: each row passed without an item, `why` = 'holding' | 'empty' (all boxes respawning) | 'missed'.
  Checked headless: forced respawn logged ghost on at 22.1 s, off at 24.1 s.
- Test tool: `studio items` = close-up of a banana, green and red on the road; `window.__tele` exposed.
- **What to check in the next 4-5 races:** boxes per race (was 7-9 with 3 rows), `boxmiss` reasons, longest
  gap without an item (was 15-48 s), hits on the player vs builds 34-35, any `ghost` stuck on for long.
  Still waiting for data (don't change yet): AI shell aggression, softer place odds, rails.

**Item distribution feels inconsistent (user 2026-10-17: "sometimes it is too much, sometimes nothing. I am not
sure. Just take note")** - races 13-24, noted only, nothing changed:
- The player's box count is steady: 7-9 boxes per race (max 9 = 3 rows x 3 laps), held items used in ~2 s
  (shields held longest, 6-12 s). The field uses 32-38 items per race.
- What swings is **when** and **what**: boxes only come at 3 fixed rows per lap, so items arrive in bursts with
  15-48 s gaps; a row the AIs just emptied (`boxRespawn` 3 s) or reached while still holding an item gives
  nothing (race 23 lap 2: 1 box, 36 s gap; race 21: first box at 29 s after a slow start; race 13: 48 s).
  Field item uses per 10 s window range 0-6 (bursts when the pack hits a row together).
- And the type follows the place (`CFG.items.odds`): leading = bananas / greens / shields (races 22-23:
  "nothing" useful), behind = reds, blue, bullet (race 24 in 5th: 3 reds, blue, bullet: "too much").
- Options when the user wants to act: more rows (4-5 per lap, the PENDING "more item boxes"), shorter
  `boxRespawn` so back-markers find full rows, softer place-based odds (fewer extremes), and add "row empty /
  holding item" events to telemetry to measure the misses.

**Build 34 (2026-10-17, NOT committed yet):** compact drawn kart, higher chase camera, km/h readout moved,
bigger items: `CFG.items.modelScale` (green/red 2x, banana 1.8x, blue 1.6x, mushroom 1.4x), item templates
rebased so their bottom is at y 0 (shells ride at road + 0.03, were + 0.15 floating), a faint glow (`emissive`
per kind) and a dark back-face outline (`OUTLINE_MAT`, child mesh made in `spawnModel`). Hit distances grew with
them: `hitRadius` 1.4 -> 1.7, `bananaRadius` 1.2 -> 1.5, shell-vs-banana 1.1 -> 1.4 m; bananas drop 2.8 m behind
(was 2.4). First race on it (race 21, canyon): 3rd, 0.20 s behind the winner (gaps were 7-22 s), 0 rail hits
(first canyon race with none), best lap 40.3 s, 2 bananas landed on Luna. One race: keep watching. Note the
bigger hit radius also makes AI shells easier to land on the player.

**Small fixes still open:** landing after the canyon jump (user and AIs get stuck / flip there, ~idx 1100-1140);
shells keep hitting the player after they cross the line (ignore finished karts as targets / hits).

**Build 31 (2026-10-17, committed locally df1a84f, NOT pushed):** Frost Peak far-peak flicker fixed (snow cap was coplanar with the
rock cone: z-fighting; user confirmed). GUI: title picks (track / driver / kart paint), how-to-play removed, mute
moved into Settings. Not tried on the phone yet.

**Build 32 (2026-10-17, committed locally, NOT pushed):** lobby reorganised (see Files: lobby camera,
icons, driver looks), drivers looks-only with flavour tags, item button icons as SVG, and the replacement AI
takes the picked driver's personality (castDrivers). Checked headless at 667x375, 844x390, 932x430; not tried
on the phone. User: the turntable kart in the lobby "is something good" (keep). Age on the hello screen is for nothing
for now (just stored; don't build on it unless asked). Still to ask: fit around the notch, the driver tag
lines (placeholders). Open idea not chosen: a
Rivals row (the 5 AIs with role icons) on the setup card.

**PENDING (user 2026-10-17, after Nova; analysed from races 12-14, build 32):**
- **Respawn ghost bug** (user: "seem to have had a bug last race", race 14 canyon, 6th). Player resets that race:
  t 50.8 'button' (stuck at 0 km/h for ~2 s after losing 112 km/h at ~106 m into lap 2, no rail/hit event) and
  t 94.5 flip after a 115 km/h rail hit, both ~100 m into the lap (start straight / banked right-hander).
  Acceleration after both resets looked normal. Ghost state is NOT in the telemetry: ask the user what they saw
  (stayed see-through? got hit while ghosted? solid inside a kart?). Suspect: `ghosted` only ends when no kart is
  within 3.2 m, so in a pack it can stay ghost (and item-immune) for long. Add ghost on/off events to telemetry.
- **More item boxes** ("to level out chances"): 3 rows per lap now (`boxRows`), player gets 5-9 boxes per race
  (avg ~7 of 9). Options: a 4th (5th) row per track, and/or `boxRespawn` 3 -> 1.5 s so back-markers find full rows.
- **Shields in last place too often**: player in 6th got 3 shields in 13 boxes (2 in a row in race 14) vs odds
  5/100 (all karts in 6th: 6/72 = 8%): mostly bad luck, but drop shield to 0 for 5th/6th (maybe 4th) in
  `CFG.items.odds`; move that weight to mushroom/triple.
- **Races 15-17 (build 33: Nova, new camera; canyon 4th, meadow 5th, meadow 4th; 4-11 s behind the winner,
  winners Luna / Bolt / Rex):** no player resets at all (so no new ghost data); rail hits down to 1-2 per race
  (were ~4). Hits on the player: 9, of which **7 red shells** (Mako 3, Bolt 3, Pip 1) + Luna's green and
  bullet: AI reds are what costs places now; watch it after the box/odds changes. Shells still hit karts that
  already finished (race 15: the player's red hit Luna 11 s after she finished): the open "ignore finished
  karts" fix. Shield in last place: none this time (6th got star, triple). **Star was weak** (all 41 stars in
  the log): it held ~108 km/h (top + 4 m/s, engine only) and gained ~20 m over its 6 s, rarely a place; a
  mushroom peaks ~130. User asked for more speed + a different sound -> done in build 33 (see Items).
- Also seen: **Bolt hit by his own red shell** (race 14, t 83.7, `hit kart 3 by 3 red`): owner should be immune.

**Note (user 2026-10-17): throw items forwards or backwards.** "I want some powers to give the option to be
thrown backwards or forwards. So the same power will show twice on screen and depending what the user want they
will slide to the proper direction." Not started. Idea as given: a throwable item shows two copies (forward /
backward) and the player slides onto the one they want, like today's slide from GAS onto ITEM (`slideToItem`).
Fits green / red shells and bananas (Mario Kart style: banana thrown ahead, shell dropped behind); the AI would
need to pick a direction too. Ask about layout (where the two copies sit vs GAS / BRAKE / joystick) before building.

**Note (user 2026-10-17): remove the side rails.** They make every track look the same. Not started; the rails
are also the walls karts collide with (+ rail reset, `wallHitLoss`, AI recovery, jump `jumpWallHeight`), so
removing them means deciding what keeps karts on the road instead (off-road slowdown? per-theme edges like snow
banks, rocks, fences, barriers only where needed). Ask before starting.

**Next**, roughly in order (agreed 2026-10-16):
- Another themed track: Frost Peak built (build 30, above); waiting for the phone test.
- **Driver looks matching their personalities** (user, 2026-10-17: will give them styles later): Rex the ace,
  Luna the defender, Mako the bully, Pip the steady one, Bolt the wild card. Each kart + driver should read as
  its character at a glance (colours, shape, maybe a signature part), and the name should show where it
  matters (results, the item warning "MAKO!"). Today they only differ by `CFG.karts` colours.
- Bully items (proposed 2026-10-17, waiting for the user's pick): Mako's odds lean to weapons, his red shells
  hunt the player from much further than `aiTargetPlayer` and he saves them for the player; maybe banana
  traps on the racing line.
- Maybe later: stronger drift as its own experiment (steering feel: ask first), track editor with shareable links, ghost of the best lap, steering-sensitivity setting.
- Push to GitHub only when the user asks.

**Someday maybe (user 2026-10-16: "may never come to life"): online multiplayer.** Sketch discussed: WebRTC via
PeerJS (works from GitHub Pages, no server; some mobile networks need a paid TURN relay) or a small WebSocket
relay. Sync state, not inputs (physics isn't deterministic): each phone sends its kart pose/velocity ~20 Hz,
remote karts are kinematic bodies drawn interpolated ~100 ms in the past. One phone hosts: countdown start time
(clock offset), item box pickups, shell hits, places, and runs the AI filling the grid. Lobby with room codes.
Collisions under 50-150 ms lag are the hard part. Remote player = another driver filling `k.ctl`-style slot.

**Deferred by the user ("ignore for now"):** the speed-feel item. That means a lower/closer camera, speed
lines, camera shake, close trackside objects and a higher top speed.



## Builds 40-44 (2026-10-17, all uncommitted, not pushed, phone-tested: ghost look only)
User asked for game-experience tweaks after the build 39 race analysis (3 races on 38-39, all meadow).
- **Telemetry caveat:** races 1-76 hold only 1 buttons race of 32 (the user says they played buttons more; check
  whether older builds logged `steering` differently). Buttons race 47: 9 rail touches, ~1.8 s lost in total, still
  2nd. Joystick: ~1.4 rail touches/race. **Awaiting the user's own buttons races** before touching button
  steering. Ideas: gentler `steerReturn` (7 -> ~4), softer first ramp, rail assist (slide along the rail).
- **Build 40 instant boosts:** `CFG.kart.boostAccel` 8 -> 150 and `CFG.items.starAccel` 7 -> 150 m/s^2, so boost
  speed (+6, star +8 m/s) is reached in ~4 physics steps. Applies to mushrooms, pads, mini-turbos, star, AIs.
- **Build 41-43 ghost look:** the rider is one baked multi-material mesh; transparent + `depthWrite false` made
  its parts blend through each other. Now depthWrite stays on, alpha 0.4/0.6 at 6 Hz. **Real cause of "nothing
  shown" (build 43):** three bakes OPAQUE into the shader, so `material.transparent` needs `needsUpdate = true`
  or opacity is ignored. Manual reset uses the same ghost path (2 s, confirmed in telemetry).
  Still possible: drop-in pop and spawn flash on respawn, blue ghost tint.
- **Build 42 rocket start:** the instant push was too much from a standing start: `rocketAccel: 8` and
  `k.rocketT` keep the old gradual push for the rocket boost only.
- **Build 44 star:** the star kart now has no kart-vs-kart collision while star > 0 (`k.passT`, solid again once no
  kart is inside it), shove on hit 3 -> 7 m/s, so it drives through rivals instead of stalling behind them.
- Not done: more item boxes (4-5 rows), softer place odds, ghost-bug watch, boxes per race (9-12 in 38-39).

## Build 58 (2026-10-17): rails, rubber band, difficulty (from a friend's feedback + the user's races)
- Rails: softer speed loss (`wallHitLoss` .01, `wallHitMax` .15, `wallScrape` .2), restitution .02, and every physics step the
  solver's rebound out of each rail contact is cut above `railPush` 2 m/s (all of it left karts embedded in the rail: stuck at
  0 km/h for 22 s). A nose-into-rail kart is swung along the rail (`railTurn`) and its roll/pitch spin damped (head-on hits
  stopped the kart dead and flipped it). Stuck rescue now counts a pedal released <1.5 s ago (alternate gas/brake tapping never reset).
- Boost FOV kick +7 (max +10): cheap stand-in for the motion blur he asked for.
- Difficulty (Settings): Hard = no rubber band, Medium = AIs >30 m ahead of the player lose up to 4% (full at 150 m), Easy = 9% and AIs 4% slower (`DIFF`).
- Lesson: `node --check main.js` does NOT catch module syntax errors; use `node --input-type=module --check < main.js`.

## Build 60 (2026-10-17): speed blur, DEBUG panel, Test Lab
- Speed blur: real radial blur post-pass (`blurPass`, scene -> half-float target -> smear from the centre, 10 taps, colour fringe) only while
  an effect is on. Strength: cannon 1, boost .55, star/rocket start .3, each x a speed factor. `renderer.info.autoReset = false`, reset per frame.
  An always-on oversized CSS overlay (first try) broke iOS painting (blank band): never keep big composited layers alive.
- DEBUG panel (menu chip / pause button; `DEBUG` const in main.js, on in the hosted copy too): track (menu only), rivals Race/Parked
  (invisible, no collisions), START AT / GO TO spots, an item you always carry, Boost / Spin out now. Debug races skip telemetry.
- Test Lab track (`debug: true`, 669 m flat): south straight with bump + pads, banked sweeper, ice north straight, R13 corner,
  R12 S-chicane, R14 + R20 corners. `spots` = control point indices. Offline check: `dev/track-check.py`.

## Builds 61-64.4 (2026-10-17): rails on the canyon, debug options, version label
- Rail code (all in `applyStabilityAssist`, tuning in `CFG.kart`): `railPush` 2 (solver may push a sunk kart out at up to 2 m/s, the rest of the rebound is cut every
  step from `world.contacts`), `railTurn` 8 (nose-into-rail kart swung along it), `railClimb` 1 (upward speed in rail contact capped at road slope + 1),
  `railFree` 7 / `railFreeBelow` 3 (player pinned on a rail with gas held is nudged along the road), `railGlide` 0.6 (a hit keeps 60% of the speed that went into the
  rail as speed along it, towards where the kart points; head-on hits used to leave ~0). Stuck rescue counts a pedal released <1.5 s ago.
- Canyon race analysis (builds 43/44/64.3): hits are logged with `idx`, `up` (tilt), `vy`. Most hits are level (up ~1, vy <1.5), so climbing is rare (only whoops 438-444, jump 1088).
  Stalls (speed -> ~0 within 1 s) cluster at **bank 1 (idx ~117-153), bank 2 (~1160-1179), whoops (~459) and the post-bridge descent (idx 870-990)**; glide fixed most other hits
  (125 km/h hits now keep ~120). Walls: one upright box per 4 samples, 0.6 thick x 1.2 high, sunk 0.5 m, 0.3 m overlap each end (`buildWalls`); on a bank the kart is tilted 12 deg against an upright wall.
  User ruled out taller walls. Build 64.4 adds `railpost` events (into = how head-on, vin/along/want/v0 km/h, v1 = speed 0.35 s later, fwd): READ THESE FIRST in the next canyon race
  to see whether the glide runs and what kills the speed afterwards (re-contact? solver? something at idx 870-990, maybe bridge colliders). Unproven idea: tilted kart vs upright wall on banks.
- Railpost result (64.5): the glide always runs (v0 ~80-100 km/h); the kart dies when its nose still faces the rail, because the tyre grip eats the sideways glide in 0.35 s.
  64.6 snapped the nose 85% along the rail on hard hits. The user rejected it ("bounce back feels weird") and it was reverted in 64.7. The user's view: stalls mostly happen when they keep pushing into the wall, so it's acceptable. Debug races are now logged (`debug: true`).
- Title screen shows `build <VERSION_N>` (e.g. 64.4, in main.js): main number = sw.js VERSION, sub-build bumped on every Claude change; race logs carry it.
- DEBUG (`DEBUG` const; on in the hosted copy too): panel opened from the menu chip / pause button. Debug options apply only to a race started with START DEBUG RACE, or changed from pause
  (`dbg.on`); the normal START RACE calls `dbgClear()`. Options: TRACK (menu only), RIVALS Race/Parked, LAPS 1/3 (`CFG.laps`), START AT / GO TO spots, ITEMS (multi-select, carried in rotation), NOW (boost, spin).
  Debug races and the Test Lab skip telemetry start and never set records. Scrolling needs the `#debug-card` exception in the global touchmove blocker.
- Speed blur = real post pass (see Build 60), strengths: cannon 1, boost .55, star .3, rocket start .3, times a speed factor (`fxTo` in updateCamera).
- Pushed up to 9c2f444 (build 62). **Unpushed:** 64.1-64.4 (rail glide/no-climb/unstick, version label, debug laps + multi-items, railpost diagnostics).
- Lesson: `node --check main.js` misses module syntax errors; use `node --input-type=module --check < main.js`. Don't run headless physics tests unless asked (the user tests on the phone).
- Kristian's list (all done): softer rails, boost feedback (blur + FOV), rubber band (reverse: AIs far ahead ease off; Difficulty Easy/Medium/Hard in Settings, `DIFF`). Unchecked: using a mushroom against a wall.

## Hit feedback plan (2026-10-17, from a friend's feedback: "falta feedback", Mario Kart 64 style, Happy Tree Friends tone)
Friend: throwing items needs sounds, being hit needs a bigger "estallido", and the impact should depend on what hit you (banana vs giant bullet should not look the same;
flies off / burns / skeleton). Voice note: cute innocent look + music, then a hit and the driver flies off = "re meme". Full plan, in order (user: do all of it down the road):
- **A (done, build 64.8): sounds.** `sound.hit(what, v)` per item (squish / thud / boom / bonk), `sound.throwRed`, throw sounds for nearby AIs too.
- **B (done, build 64.8): per-item reaction, visual only.** `HIT_ANIM` (syncMeshes) + `HIT_FX` (hitBurst): banana = fast 3-turn spin + hop, shells = tumble end over end,
  blue = double tumble + high hop, star/bullet = cartwheel. Needs phone test (flips may clip the road, tune `hop`).
- **REQUIRED with C/E: add an age / content-warning banner (user request) in the same build as the first gore animation.**
- **C (todo): burn / char.** Dark tint on the driver + kart, flames and smoke ~1 s after a shell/blue hit; maybe an X-ray skeleton flash (needs a skeleton model per rider: costly).
- **E (todo): flying driver.** Eject the driver mesh as its own object (ballistic arc + spin), put it back in the kart after the spin. Cartoon only (stars, smoke, hats/wheels), no blood.
- **D (later, not recommended yet): real animations / ragdoll.** Riders are baked SkinnedMeshes with no rig to play; large and risky on a phone.
- More feedback ideas: camera shake on hit, screen flash, hit-stop for ~80 ms, bigger HIT messages.

## Hit motion plan (2026-10-17, decisions): every hit = launch, flight, crash, recover; all scripted (not physics)
Motion per item (user: it must make sense for the item; everything ends as a gore animation later, so build the motion first):
- **Star / bullet:** flung sideways, away from the attacker, to the nearest wall; speed fixed so a kart near the wall gets a gentle shove and one mid-road a hard one; the wall crash is the ending (bullet harder + longer).
- **Green / red shell (todo):** pushed along the shell's travel direction (from behind = thrown forward, head-on = back), tumbles, lands with bounces. Red = longer arc.
- **Blue shell (todo):** blast from above: straight up 6-8 m, slow tumble, heavy drop + dust ring, shockwave pushes nearby karts outward.
- **Banana (todo):** no push; keeps momentum, loses grip, slides + spins; only crashes if the slide reaches a wall.
- **NEW ITEM: bomb (todo, dropped like a banana; more items later, where they appear is decided later).** Its hit = blast + burning kart, ending as the on-fire skeleton (the gore ending C). Needs the age banner.
- Decisions: hit time depends on the item (bigger consequence = longer) and should tie to how likely the item is (`CFG.items.odds`: rarer = nastier). Applies to AIs too. Walls: the user plans to keep them but
  decorated and aligned with the track (they look bad now): the crash logic uses `track.wL/wR + curb`, so keep it tied to those, not to the wall meshes.
- **Build 64.9 (done): star + bullet wall launch** (`startWallLaunch`, `stepLaunch`, `wallCrash`, `CFG.items.launch`, visual in `syncMeshes`): sideways 1.25-turn cartwheel across the road, wall crash (sparks, `sound.crash`, buzz), settle upright. Untested on the phone: check direction (away from attacker), landing pose, whether the rail code fights it.
- **Build 64.11: bullet splat.** Bug found in 64.9/64.10 telemetry: a bullet from straight behind (attacker within 0.5 m laterally) or a victim already near its wall (< `minDist` 4 m) got a 0.12 s blip, so nothing visible happened (hits at t=13/104 s all show a wall contact 0.1 s later at ~0 km/h).
  Now the bullet flattens such a kart instead (`launch.splat`, `splatFx`, squash in `syncMeshes`: y scale 0.25, widened, held, pop back). Star is unchanged; the todo for a star answer is dropped (user 2026-10-17: the star works well).
- **Build 64.13: hit telemetry for the launches.** `hit` events now carry `mode` (splat / wall / spin), `kmh` (victim speed before the hit), `idx`, `lat` (victim lateral offset, + = left), and for star/bullet `dist` (to the wall), `away` (victim minus attacker lateral) and `dur` (flight s).
  New `crash` event (mode, kmh right after, `v` = launch speed) when the wall is hit or the kart is flattened, and `hitend` (mode, kmh, idx, lat) when the kart is back in control. Analyse: does a `wall` hit end with `kmh` ~0 and a `rail` event soon after (the rail code fighting it)?
- **Build 64.14 (from the first 64.13 debug race):** the bullet's hit zone is 2.3 m, so a from-behind hit has |away| 0.7-2.3, never < 0.5: only the two grid-start hits splatted. Splat now fires for |away| <= `splatLat` 2.5 (or dist < 4).
  Also seen: a wall launch ends at ~0 km/h (`hitend` kmh -1..7) and the real rail contact fires slightly before the scripted `crash` (target `wL + curb - 0.7` touches the wall). Candidates if it feels bad: stop 0.3 m further in, keep some speed after the crash.
- **Build 64.15: why did two bullet hits show no animation?** The 64.14 race (log) has 3 splat hits on the player (t=34.8, 37.9, 41.1; all `hit` + `crash` + `hitend`), no ghost / reset / blocked events, so the "missed" ones never reached `spinOut`'s logging.
  New events: `hitskip` (player only: `spinOut` refused, with why = spin / star / bullet / ghost / finished) and `near` (a star / bullet kart passed 2.3-6 m from the player without a hit: `d`, `away`).
  If `near` shows d ~2.4-3 m at the missed moments, the bullet's visual hull is wider than `bumpRadius` 2.3 (raise it); if `hitskip` shows up, read `why`.
- **Build 64.16:** user clarified the "no animation" hits still change their movement. New `kbump` event (player only): kart-to-kart contact with `with`, `imp`, and whether that kart has a bullet / star / is spinning (`mine` = the player is spinning). Read it together with `hit`, `hitskip`, `near` in the next race.
- **Build 64.17: two causes found for "hit with no animation" + "side hits don't launch" (64.16 race log).**
  1. `dbgTick` (every frame, DEBUG on in all builds) did `if (k.body.collisionResponse === park) collisionResponse = !park` for every AI, which switched a bullet kart's solid-off (set in `useItem`) back on every frame: bot bullets became solid, shoved the player (`kbump` bullet:true, imp 11-18, then the bullet kart hung at 2.6-3 m behind, `near` d 2.6-2.8, never inside the 2.3 m circle) with no hit. Now collisionResponse is only touched when parking changes (`k.dbgParked`).
  2. The bullet's hit zone was a 2.3 m circle on the centres; the hull is 2.1 wide, ~3.3 long. Now a box in the bullet's frame (`CFG.items.bulletHalfW/Rear/Front` 2.2 / 3.0 / 3.4); stars keep the circle.
  Check in the next race: `kbump` with bullet:true should be gone or be followed at once by a `hit`.

## Builds 64.18-64.21 (2026-10-17, all untested on the phone)
- **64.18/64.19 rear-view mirror:** second camera 1.6 m behind the kart rendered into a 320x112 target, drawn flipped in a scissored box top-centre (`mirror`, `renderMirror`, `layoutMirror`; `#mirror-frame` is the border). TIME/BEST pills sit either side. (64.18 was empty: `#include` needs its own line in a ShaderMaterial.)
- **64.20 hit motions + bomb** (`CFG.items.hit`, `startHit`/`stepHit`/`blastVictims`/`bombBlast`/`updateBurn`, visuals in `syncMeshes` for `launch.mode`): shells = shove along the shell's travel + tumble + bounces; banana = keeps momentum, slides sideways, 3 spins, tyre smoke; blue = straight up 7 m, drop + dust ring, bystanders pushed out; **bomb** (new 10th item, dropped like a banana, ITEM_TYPES/odds/Mako itemOdds extended) = same blast + flames/smoke for 3.5 s. Burn is flames only (no char tint, no skeleton, no flying driver yet), so the age banner is still owed with C/E.
  **Telemetry added:** `hit` now has `mode` (spin/splat/wall/shove/slide/blast), `dur`, and per mode `rel` (shell dir vs victim heading, +1 = from behind), `v`, `hop`, `flips`, `lat`, `turns`, `side`, `up`, `push`; `crash` (`blast`, `shove-wall`, `slide-wall`), `hitend` (+ `moved` m, `crashed`), `blast` (who, caught, radius), `bombhit`/`bananahit`, `shellend` (hit/drop/life/bounces), `burnend`, `jserror` (any JS error/rejection on the phone).
- **64.21 vertical view** (Settings -> VIEW, `kartrush.view`; `#app.vertical`): upright layout, no GAS button, auto-gas (off while braking, lifts at >70% speed with steer >0.6), drag anywhere on the lower 68% to steer (floating centre, `#vsteer`), brake bottom-left, item bottom-right, wider FOV (`viewFov`), mirror smaller with TIME/BEST under it. No rocket start in this view (gas is automatic). Menus/overlay screens were NOT redesigned for portrait: check them. Race record has `view`; the `s` samples show 'g' from the real gas state.
- **64.22** shells throw farther (`CFG.items.hit.green/red`: speed 34/42, hop 3.6/5, flips 3/4, about 23/35 m). **64.23-64.28** vertical controls iterated: halves tried, then arrow buttons (wide rectangles, item between, no brake, no gas, Easy-only unless a debug race: `effectiveDiff()`), pause left / reset right at 54% height, TIME/BEST+LAP in one top bar (`#lapbox` is moved into `#hud-top` by `setView`), mirror under it, minimap top level with the mirror (`--row-y`, `--mirror-y`), position badge "6th /6" small, red warning `#warn` under the mirror (`--warn-y`, both views). **64.29** fixed `kartrush.view` never loading (const TDZ at boot).
- **64.30-64.39 HUD/button style:** vertical safe-area (`--safe-b`) for speedo + buttons; chunky 3D buttons (8px dark bottom edge, press sinks 8px, instant press, 0.05s snap-back), steering arrows navy `rgb(20,24,60)` with white arrows; **landscape got the same style in 64.39** (style only, shapes/positions unchanged).
- **64.35/64.38 auto-gas (vertical):** always on; `autoLift()` lifts only when coasting (6 m/s^2) is needed to reach the racing-line corner speed `sqrt(22 x lineRadius) x 1.1` (`AUTO_GAS`); logs `lift` events (on/off, idx, kmh, r, dur). The 64.37 race showed 68 lifts of 1-4 s on ordinary bends with the 64.35 centre-line version: **check the next vertical race's `lift` events** (should be short and rare).
- **64.36 telemetry:** abandoned races (app backgrounded/killed) were never logged; now `teleHidden()` sends a partial record (`end:'hidden'`, `partial:true`) on visibilitychange/pagehide; a finished race may appear twice (partial + full).
- Still owed: age banner with the gore endings (C char/skeleton, E flying driver); star's own wall-splat answer; mirror/hit motions/bomb/vertical all need more phone feedback. Nothing committed or pushed since 9c2f444 (build 62); sw.js VERSION still v64.
- **Builds 64.40-65 (2026-10-17) menus for the vertical view + small items** (`sw.js` VERSION v65, shown as build 65): all menu CSS is in blocks at the end of `style.css`, scoped to `#app.vertical` (landscape untouched). 64.40: lobby stacked (logo/START top, kart gap, RACE SETUP bottom, vertical backdrop; `lobbyCamera`/`layoutLobby` got a Y view offset `lobbyShiftY`, kart further back via `vert`), driver/paint picker stage on top (38%) + cards below, results/pause/help/settings stacked, SCREEN (flip) row hidden, GAS/BRAKE/ROCKET help tiles (`.tile.ls`) hidden. 64.41-42 **track picker** (both views): `#pick-screen.tracks` = `#track-preview` (big 2D map + name/length/laps/record, `trackPreview()`; `#tp-view` is the slot the 3D track overview replaces later) beside/above a column of compact cards. 64.43 Settings card scrolls on its own (BACK stayed off screen in the turned landscape, ~390 px tall) and the touchmove block now allows `.settings-card`, `.help-card`, `#results-screen`. 64.44 hello screen (vertical): name, age stacked, keyboard, wide go button under it. 64.45 **player's green shell auto-aims**: closest rival within 28 m and 70 deg of the nose, else the centre line 22 m ahead (AI shells unchanged). 64.46 no "Press GAS on 1" tip in the vertical view. 64.47 **the game starts in the vertical view** unless the player chose Landscape (`savedView()`: only with no saved view and no profile, then saved; existing players keep theirs). Not phone-tested yet: all of the menu layouts and the camera Y shifts.

- **Hit motions approved on the phone (user 2026-10-17):** bomb (with the driver ejected from the kart, builds 65.3-65.5: camera follows the driver, `bombFire` explosion; bones deferred), star, bullet, green, red, blue shell, banana. Still owed: burn/char + skeleton and flying-driver gore endings (with the age banner), bones.

## Builds 69.1-69.4 (2026-10-18, easy-mode rework; untested on the phone beyond 69.3)
- `DIFF` is now the integral difficulty table (`grace`/`graceAI` ghost after a hit recovers, `cap` AI top pace, `from` rubber-band start, `catchUp` player push when far behind, `calm` no AI weapons at the start, `leadCool` min seconds between AI shells at a leading player, `blue` odds share, `blueShield`, `weapons` = 1 everywhere: cutting AI weapon odds inflated shield/star/mushroom shares and leaked the pace cap). Logged: `grace`, `hitskip` (player + AIs in grace).
- Findings from 9 easy races: margins swing +0.03 s .. +140 m .. -180 m; hits that shove into rails (red at 140 km/h, star at the line) cost 10-30 s. Wall crashes are part of the gore identity: keep them. Open ideas: two-sided band (AIs far behind speed up), stronger player catch-up.
- 69.4: red shells go to the nearest kart ahead (no player preference); canyon banks 12/8 deg -> 7/5 deg with longer ramps; the chase camera rolls with the road (`camState.bank`, up = road normal). 15 of 70 canyon rail hits were inside the old banks.
- **Next (user, 2026-10-18):** stronger player catch-up. Design rule: 3 levels, and a clean run on EASY should feel like a runaway (so the player knows to try Medium), so do NOT add the two-sided band to easy; a bound on the lead, if any, belongs to medium/hard. Auto shield (easy `blueShield`) = a blue shell aimed at the player first gives them a shield bubble, so the shell shows BLOCKED.
- **70.1: easy `blueShield` switched OFF** (the free bubble before a blue shell, added in 69.2, was never agreed with the user). TODO: protect a leading player from blue shells by other means (e.g. fewer / later blue shells at the leader on easy, a warning + time to react, or a shield-friendly item roll for the leader); `blueShield` code stays in `useItem` for now.

- **Note 2026-10-18 (star-at-start question, no code change):** user saw a bot with a star right at the start while they got no box. Race 70.1 telemetry (Frost, easy): Pip rolled a star at t=4.4 s in 3rd (3rd-place star odds 5/85 ~ 6%: luck, same table for bots and player); the player logged `boxmiss` on the first row (idx 60; grid bots take the boxes first). Odds table gives stars only from 3rd place down (0% in 1st/2nd), so a leading player sees none. User decision: KEEP AS IS. If revisited: block bot stars for the first ~10 s / lap 1 (recommended), or a small star chance for 2nd.
- **70.2 (2026-10-18):** Test Lab sweeper looked half grass: its 10 deg bank dropped the low road edge ~1.5 m under the flat meadow ground plane (y=0). `shapeTrack` now lifts the whole road by |bank| x (halfWidth + curb) on meadow-theme tracks. Not phone-tested; if the raised bank looks odd from outside, lower the lab's bank instead.
- **70.3:** Lab sweeper bank 10 deg/35 m -> 5 deg/45 m (user: still too inclined after 70.2; the 69.4 bank cut only touched the canyon). The 70.2 lift scales with the bank, so the road's rise halves too.
- **70.4:** green shells (bots too, B) aim at the nearest kart ahead / road centre 22 m ahead instead of the kart's nose; any green whose first 14 m would end past a wall flies along the road instead (C). Rejected: immunity until first bounce (the bounce-back is the dangerous moment: a bot hit itself at age 0.7 s, kart 4 idx 280, lat 4.5). Check next race: shellend with victim == owner should vanish.
- **70.5:** banana slips no longer give the post-hit ghost (`k.noGrace`, set in spinOut, cleared at recovery). Other hits keep DIFF grace.
- **70.6 (2026-10-18): shape-test tracks, debug only, meadow theme, no new scenery:** `tech` Tech Run (1049 m, 20 points, tightest R12, one 0.6 m bump) and `flow` Big Flow (1485 m, 17 points, tightest R21, fits the 700 m ground). Sizing rule from the user: long enough, not boring; ~1000-1500 m (40-55 s laps), cap ~1800 m. `dbgActive` now follows `track.def.debug` (no records on these). Offline check script: scratchpad tr.py (Catmull-Rom length / min radius / self-gap). Not phone-tested.
- **70.7:** third shape test `long` Long Flow (Big Flow x1.2, 1782 m, tightest R25, extents +-290 m) for the user's 'is 1800 m too long' check.
- **70.8:** the 3 shape tracks have `plain: true`: meadow builds only the ground (1400 m plane) - no trees, mountains or clouds. The meadow's ring of mountains (r 240-280) stood on the big loops' road.
- **70.9:** debug track `spiral` Spiral Run (1985 m): Long Flow ring x0.85 + a 2.5-turn helix (R42, 3 stacked levels 10 m apart, up to y 25, 5% grade) then one long descent to the line. Offline-checked with dev/track-check.py. Not phone-tested. Watch: catch-up/stall on the helix, rails, camera on the climb, AI speed on the grade, 'fell' resets.
- **70.10:** Spiral Run cut to 1794 m (outer ring x0.74 instead of 0.85; helix unchanged). Tightest R14 at the helix exit (two ~R14 corners at (49,117) and (53,165)); box rows/pads re-spaced for N 1929.
- **70.11:** Spiral Run edited in place (no new track): after the helix top the road stays flat at y 25, then an 8 m drop face (idx ~1290-1330, steepest -80%): karts leave the lip and fall (gravity 20, ~0.9 s) onto the lower level (y 17), 80 m flat landing, one gentle descent to the line. First part cut: start moved to (91,-137) (ring points 0-2 dropped). 1803 m, N 1938, tightest R16. No pads/boxes near the drop. Watch: landing flips/resets, 'fell' resets while airborne, AI approach speed, place tracking (nearestTrackIndex) across the drop.
- **70.12 (2026-10-18): road gaps + Spiral Run v3.** New track feature `gaps: [control point index]` (buildTrack `gap` array): the road between that control point (lip) and the next (foot) has no surface, curbs, rails, colliders or safety net (makeRibbon / buildRoadBodies / buildWalls skip `gap[i]`). Spiral Run: helix tightened (R34, ~6% grade, was R42 5%), flat top, wide turn, 70 m straight with 3 boost pads (idx 1195/1213/1231), lip idx ~1255, hole 32 m (foot idx ~1293), 14 m fall to y 11 (was 8 m, y 17): boosted 32 m/s lands ~38 m past the lip, unboosted ~31 m = falls in the hole (reset 'fell'). 60 m landing run, then one gentle descent. 1806 m. Not phone-tested. Watch: landing flips, AI jumping the gap, place tracking across it, kart falling short getting reset, pad boost length.
- **70.13 (2026-10-18): red boost pads + shorter hole.** Race log of 70.12 (spiral, easy): the 32 m hole was not cleared by boosted karts (123 km/h at the pads, ~34 m/s); only a star kart (158 km/h) crossed. Falling karts respawn ~47 m before the lip (idx ~1202) at 0 km/h and keep failing (reset loop every 1.5 s, 'flip up=0.90 wheels=2' on landing in the hole). Fix: **red pads** (the user rejected shortening the hole: it stays 32 m, foot idx ~1293): `pads: [idx, lane, 'red']` = a 5 m strip across the whole road (red, white chevrons), sets `k.redT`: top speed + `CFG.items.redPadSpeed` (10 m/s) and `redPadTime` (1.6x) longer than the orange (+6). Spiral has an orange pad at 1195 and red ones at 1222 and 1240. Check in the next race: `reset` events near idx 1200-1290, who clears the gap.
- **70.13 note:** the user said keep the track as it was (3 orange pads at 1195/1213/1231, 32 m hole) and only ADD the red boosters (1222, 1240).
- **70.13 clarification:** the user wants NO orange pads on Spiral Run's approach: only 3 red full-width boosters at 1228/1238/1248, right before the lip (1255). Gap unchanged (32 m).
- **70.14 (2026-10-18): Spiral Run v4 + `bankRuns`.** Helix is a cone (R40 -> R30), climbs in steps (per turn: plateau 60 deg, +5 m ramp over 120 deg, twice; grade up to ~10%; coils stay exactly 10 m apart), with a long bank: new track feature `bankRuns: [[from idx, to idx, deg, easeIn m, easeOut m]]` (cosine ease, side from the bend at the middle, outside raised; applied before the meadow lift) = 9.5 deg, 150 m smooth entry inside the spiral, 75 m exit. User's reason: the Lab bank was disliked for its rough entry, not its angle; steeper is fine on tight turns. Lip idx 1274, foot 1312, N 1961, 1823 m; red pads re-spaced (lip-27/-17/-7), box rows re-spaced. Not phone-tested; user will tweak after testing. Watch: AI/auto-gas on the 10% ramps, camera roll through the bank, lift under the bank (meadow lift adds up to ~1.6 m).
- **70.15 (2026-10-18): Spiral Run safe additions (from the user's Gemini suggestions, in Spanish; the rest is for after testing).** (1) `axis: [x, z, r, h]` = a striped tower in the middle of the helix (meadow `plain` branch; no collider: the inner road edge is ~10+ m from the centre, r 7); (2) `levelColors: {from, to, step, colors}` colours the curbs by height: blue / yellow / red (the top coil and the straight to the lip); (3) orange pads on the OUTER lane (-6; the spiral turns left) at the middle of each of the 5 ramps (idx 473/600/720/833/939). Deferred: open outer edge (no rails: karts would fall, needs a per-side rail option), obstacles in the inner lane (AI can't avoid statics), narrowing the top coil (4th control-point value: 18 -> ~12 m, not 50% every turn).
- **70.16:** user feedback on 70.15: (a) the ramp pads were only on the outer lane -> now `'wide'` pads (`[idx, 0, 'wide']`): orange (normal boost), full road width, 4 m strip; (b) the level colours were on the curb (a strip on the floor) -> now on the RAILS (`levelColors` read by buildWalls; curbs back to normal); (c) the central tower is not visible from the ramp (the chase camera looks along the road, the centre is off to the side): kept for now, the user is thinking about the centre piece; candidates: arches over the road at each ramp start, posts just outside the inner rail, level signs.
- **70.17:** curbs (the floor strips) use the same level colours as the rails again (blue / yellow / red by height).
- **70.18:** race 70.17 (spiral, easy): kart 0 crossed the gap at ~163 km/h (red pads) and had 27 km/h one second later (kart 5: 150 -> 9): the 14 m fall onto the flat landing eats the speed (~42 m/s forward, ~24 m/s down = 30 deg into a flat road). Landing is now a ramp: foot 7.5 m below the lip (y 17.3, idx ~1309), 25% down to y 11 over ~26 m, then flat. Gap (32 m), lip idx 1274, red pads unchanged. kart 2 fell short twice (expected without the red boost). Check next race: speed 1-2 s after the foot (should stay > 120 km/h for red-boosted karts).
- **70.19:** user hit the receiving edge in 70.18 (~2 m short; foot y 17.3 needs ~38 m/s). Foot lowered to y 15 (10 m below the lip, idx ~1310) with a ~15% ramp over ~30 m down to y 11. Parabola maths (gravity 20): from the lip a kart at v m/s is 10*(32/v)^2 m below the lip when it reaches the foot, so y 15 is cleared from 32 m/s (boosted); unboosted (26 m/s) falls short. Centre piece idea (user image): steel lattice tower with platforms and truss catwalks/bridges from the tower toward the track + chevron signs; discussed, not built.
- **70.20 (2026-10-18): Spiral Run centre piece (visual only, basic shapes; from the user's image of a steel lattice tower with catwalks).** `axis: [x, z, r, h]` now builds (buildMeadow, plain branch): a tower (r 7.5, 34 m), a platform ring every 5 m coloured by level, radial bridges (deck + rails + posts) every 5 m of height turning 67 deg, two per height (opposite), each stopping 2.5 m short of the inner rail (length = 19 - 0.4 y - 2.5 - r, so ~7 m low, 2 m at the top as the cone tightens), and `signs: [idx...]` = yellow '<<<' chevron boards on posts just outside the inner rail at 440/565/685/800/905 (the start of each ramp). No colliders. Next if liked: longer catwalks crossing between the levels, a lattice look (columns + braces), more signs.
- **70.21:** user could not see the centre bridges from the spiral (the chase camera looks along the road, the centre is off to the side; the 70.20 radial stubs stopped inside the inner rail). Bridges are now 10 gantries that cross OVER the road (tower to 13 m past the centre line, 6.5 m above the road at that spot, 3.5 m under the coil above), spread along `def.helix = [374, 965]`. Cone answer: R40 at the bottom, R30 at the top (narrower at the top).
- **70.22:** DEBUG panel row SELF DRIVE (Off / On, `dbg.self`, off by default and cleared with the other debug options): stepPhysics gives the player's kart `newAI(0)` while on (items too, via updateAI -> updateAIItem) and removes it when switched off (`k.selfAI`). Only in debug races (`dbg.on`). The finish's lap-of-honour AI is unchanged. Not tested: stuck/rescue for the player now uses the AI watchdog.
- **70.41-70.42 (2026-10-18): bomb gore animation pass, from a frame-by-frame film (`dev/test.sh film`, frames + film.jsonl in dev/shots/b70-583ce94+dirty-film-bomb/).** Found: camera rose rigidly with the skeleton (launch read as a drone lift, skeleton tiny at the right edge behind the reset button), eye 2 homed on a moving camera and left the screen, then popped onto the lens big (r 0.24) for 7 s, skeleton landed 9 m off the road with the kart out of view, camera clipped the start gantry, blood drew as needles (stretch up to 14x), decals capped at 110, smoke in front of the fireball (dark hole), double long slow-mo. Fixes (70.42): camera stays behind the kart, pulled back 2.6 m + up, aims at the skeleton (`camState.ej` blend); skeleton thrown forward down the road, kept inside the rails, ground = road under it (`nearIdx`); eye 2 on real time: pops out of the socket (0.22 s), then a camera-space curve to its spot on the glass (upper left), tumbling then pupil to you, impact = squash + jolt + squish sound + splat bursting out (`uGrow`); lens eye r 0.16, slide 3.2 s, gone by 4.2 s; blood stretch <= 3.5x, slower bursts, DOT_MAX 240; landing slow-mo 0.4x for 0.55 s, zoom -14; smoke starts 1.6 m up. Not phone-tested.
- **70.43-70.46 (2026-10-18): bomb gore build 1 of 2 (sound + camera + eyeball); flesh/gibs are build 2.** From the user's feedback on 70.42 ("still feels cheap", no squash/bloody sounds, baby sounds, camera did nothing): **Sound** (sound.js): layered `explosion(strength, ring)` (chest thump + sub + crack + roaring body + rumble tail + debris, ear ring on the player's own hit), `splat`, `bones`, `eyePop` (plop + wet squelch), `whoosh` (rushes as the eye flies at you), `eyeSplat` (lens), `landing` (thud + splat + bone cracks + rattle), `pop` (rider back in the seat), `patter` (drops hitting the road), `setDuck` (music pushed down + low-passed through `musicLP` while the skeleton flies; `render()` drives it). The lens used `sound.hit('banana')` (a cartoon boing) in 70.42: replaced. DEBUG panel row **GORE SOUNDS** (Full / Blast / Eye pop / Eye splat / Landing / Splat / Bones) plays them without a hit. **Camera** (`cineCamera`, `camState.ej`): runs on REAL time (bullet time: the world is slow, the camera is not); FOV 102 -> 74 (`CINE_FOV`; the portrait view is narrow, tighter cut the skeleton off); the throw = a lagging follow with a swing to one side, so the skeleton climbs and falls in the frame (screen x -0.56..0.54 vs a locked -0.1..0.04 before); the landing = low and close, circling and pushing in (4.4 -> 3.3 m), dutch tilt, roll shake; on the flight back it swings behind the kart early so the skeleton comes at the lens along the road (off screen 4/146 frames, was 13 when it whipped past). Landing slow-mo 0.3x for 0.9 s then ramps (`GORE_LAND_END` 1.5). **Eyeball:** the pupil was never visible because `lensFlip` turned it away from the camera (the eye's +Z is the pupil; camera.quaternion alone faces it): removed. Iris/pupil bigger (wide, terrified), a wet glint, rounder, tips up as it slides; pop 0.3 s + flight 1.1 s; lens eye r 0.125 (the 74 deg FOV made 0.16 huge), spot nearer the middle. **Smoke** thinner and lighter (12 particles, alpha 0.28, starts 1.8 m up). Verified headless with `dev/test.sh film` + `dev/film-report.py` (0 page errors, all sound functions run); NOT heard or felt on a phone. Still owed (build 2): flesh on the bones, stripping the rider, gibs, bleeding during the flight, blood needles at the landing burst, marks on the kart.
- **70.47-70.48 (2026-10-18): bomb gore build 2 of 2 (flesh).** The user liked build 1 ("much much better") and asked for flesh. **Strip:** the rider stays visible for `GORE_SWAP` 0.1 s after the blast while ~30 gibs (`spawnGibs`/`updateGibs`: smooth lumpy wet chunks from `lumpGeo`, thrown 5-14 m/s, bleeding while they fly, a splat decal on the first landing, bounce, lie ~9 s, throttled `sound.splat`) and a 46-particle red mist burst out of it, then the skeleton replaces it (`e.skelShown`; the rider-visibility line in syncMeshes reads it). `sound.gibs()` = a ripping burst + staggered splats. **Skeleton:** 1.9x (was 1.5), wet glossy meat (`lumpGeo` lumps, 1.25x), flesh left on the ribs, forearms, upper arms, calves, thighs, scalp, cheek, pelvis; bone material got an emissive (the green grass bounce had turned it olive). **Guts:** three entrails (`startGuts`/`updateGuts`, the eye nerve's chain simulation, tube rebuilt per frame) hang from `userData.gutAnchors` and whip with the skeleton; removed in `endEject`. **Bleeding** along the whole throw (28 drops/s of game time, inheriting 30% of its velocity). **Blood drops** chubbier (lathe profile, stretch <= 1.7, width 0.9 sz; the thin 3.5x stretch read as needles), fewer at the landing (45 at 6 m/s), `BLOOD_MAX` 900. **Scorch:** the kart body goes dark for ~8 s (`k.charT`, bodyMesh.material.color, every bomb victim) and a black scorch mark stays on the road (`scorchMark`, 20 s, every bomb blast). **Boot:** `goreWarmObjects()` adds the skeleton, eyes, lens quad, gib mesh and guts parts to warmUpShaders, so the first hit compiles no shaders mid-race. Verified headless with the film (0 page errors); not heard / felt on a phone. Film note: the hit lands at the start line, so the red gantry beam shows in some frames (a test artifact); `__resetKart(__k, 300, 0)` before the throw left the kart at 0 km/h (cause not found), so the film does not use it. Not yet seen clearly in frames: the guts (hidden among the meat). Ideas left: bones breaking, a blood trail on the kart seat, dismembered limbs.

## Five-track plan and build 71.1 (2026-11-01)
Goal from the user: ship at least 5 playable, varied tracks with different themes. Agreed lineup: Green Valley, Canyon Run, Frost Peak, then (phases 2, 3) Tech Run as a daytime harbour and Spiral Run as a volcano, shortened to ~1500 m with 3 laps. Big Flow / Long Flow dropped (96-100% flat-out). The user tests **track by track** on the phone: finish one, wait for feedback, then the next. Tech Run has only 1 logged race and the user doesn't remember it: they must play it before phase 2 is committed to. Rails: the user chose removing them on some stretches (done as run-off, see tracks.md).
Analysis tools were one-off, in the session scratchpad: an accelerated headless sim (fake clock, drawing off, ~3.5x real time; personas: vertical auto-gas, skilled lift/brake, deliberate run-wide). Telemetry note: `end: 'hidden'` records are partial copies of a race that may also have a final record, so dedupe by `at` (keep the record with the most events) before counting races or events.
- **71.1, Green Valley only (not phone-tested):** phone rail hits cluster at the hairpin apex (idx 280-320, arriving at 95-130 km/h), so: pad 200 -> 170 (it fired karts into the hairpin and the auto-gas lifted right after), hairpin half width 9 -> 12 on the outside, chevrons. Run-off on the sweeper idx 600-690. Farm scenery. Headless: 14 normal races, 0 JS errors, every kart finished; hairpin rail hits inconclusive (3 of 10 and 5 of 13, vs 3 of 9 and 1 of 7 before; few races, and the bots drive the centre line). Run-wide bot (1 s of full lock at ~120 km/h): 3 of 3 clean with 17 m/s grass, 3.3-9.4 s on the grass, the long ones after a nose-on stop at the fence. Draw calls 214 -> 240, triangles 492k -> 524k.
- **71.2, from the first phone race on 71.1 (Safari tab, landscape, Medium; 1 race):** the user saw an old-looking GUI at launch, a near-crash at the race start, "extra trees poorly placed", and the RIGHT button not working during boosts until the finger was lifted and pressed again.
  - *Old GUI:* the raw lobby before main.js runs (no view class or sizes: clipped landscape layout, HUD showing through); long on a new origin (the Mac's IP changed: .38 -> .25, so nothing cached and a fresh profile). `#boot` splash until `#app.booted` (style.css).
  - *Hitches:* frames of 107-872 ms in the first 16 s, then one of 124 ms in the rest (earlier first races: 0-3). The farm scenery of 71.1 was removed (user: won't ask for scenery that costs fps; `buildFarm` is gone, only chevrons stayed): draw calls 216, triangles 492k, as before it. `warmUpShaders` now draws every object once with culling off (compile() doesn't upload buffers or build iOS pipelines). Riders are pooled (`riderPool`): `startRace` rebuilt them, 520-980 ms on the Mac; now ~280 ms on the first start, 3-5 ms after. Not yet measured on the phone. Telemetry now logs `slow` during the countdown too, and `gpulost` / `gpuback`.
  - *Steering:* boost doesn't reduce steering (yaw rate ~1.15 rad/s with or without it). Two real causes found, plus a logger for a third: (1) **rail seams:** a kart's nose can hit the END face of the next rail box, a normal along the road, and stop dead. In the user's races 48 of 172 rail contacts collapsed (>= 40 km/h to <= 25 in 0.35 s), 27 of them glancing. `railSnag` detects it (contact normal > `railSeam` 0.7 along the road): not a hit, and the speed along the road comes back, none into the rail, `railSeamOff` 1 m/s off it. Giving ALL the velocity back dug karts in (34 of 39 'rail' resets within 1 s of a seam). (2) **Pinned:** steering into the rail you touch kept the nose in for ~3 s; below `railPinSpeed` 12 m/s the player's wheel ignores that direction. (3) Unproven: the system dropping a held button. Events `inputdrop` (non-pointerup release), `steer` (press / release), and `side`, `btn`, `steer`, `boost` on `rail` will show it: READ THESE in the next race where the user reports it.
  - *21 headless races (meadow, canyon, frost; vertical + skilled), 71 -> 71.2:* stalls 22/46 -> 11/45 rail contacts, glancing ones 18 -> 9, player resets 8 -> 5 (none 'stuck'), AI resets 29 -> 32, laps unchanged, all finished, 0 JS errors. This may also help the open canyon wall stalls. Pin test (into the rail, nose 20 deg): min 1 km/h -> 32-35 km/h.
- **71.3 (2026-11-01):** phone race on 71.2: "better", no freezes or fps drops noticed (2 races: 1 slow frame of 114 ms, in the countdown; no `inputdrop`, no `gpulost`). Landmarks back, batched (tracks.md 'Green Valley landmarks'). In-race draw calls 216 -> 186, triangles 492k -> 504k (headless, ~1 s after GO). Grass plane got polygonOffset: road and grass z-fought in some headless frames (green road, grey streaks), 1 of 8 shots before, 0 of 16 after; not known whether it ever showed on the phone. `dev/test.sh` runs Chrome with `--mute-audio` (user plays music while tests run).
- **71.4 (2026-11-01):** phone on 71.3: scenery "much better", grass "feels as it should"; felt something slow near the end of a race, but that race logged nothing over 64 ms after t=51 of 100 s, and the log couldn't see steady drops under 50 ms: new `fps` event every 5 s (fps, worst, calls, tris, idx): READ IT if they report slowness again (phone heating up?). The user asked about the riders' cost: rival riders at 1/4 detail, no rival rider shadows, mirror scene redrawn every other frame (see drivers.md). More scenery paid for by that (tracks.md).
- **71.5 (2026-11-01):** phone on 71.4: hills "really good", rivals "look fine", "a couple of drops by the start". The new `fps` log: steady 59-60 fps from t=24 s to the end, worst frame 21-24 ms; the race's only big frames (10.09 s 923 ms, 14.20 s 563 ms, 15.14 s 422 ms) each fall on a `ghost` on event (10.07, 14.20, 15.12). 71.1 matches too (10.15 -> 10.17 716 ms; 14.68 -> 14.68 872 ms). Cause: `m.transparent` changes the shader (OPAQUE), so three.js compiles a program mid-race. It didn't happen in every session (71.2, 71.3: no such frames; maybe a shader cache on the phone), so judge the fix over several races. Fix: `warmUpShaders` draws kart + rider meshes once with kept transparent clones (`ghostMats`). Headless: programs flat at 65 through repeated ghosting (71.4: 57 -> 61). The 275 ms frame at the START tap is `sound.unlock` (312 ms on the Mac, first tap only, before the countdown): left alone.
- **71.6 (2026-11-01):** the user liked the hills of 71.4 and asked for scenery that feels less empty and more integrated with the track. See tracks.md. Not phone-tested.
- **71.7 (2026-11-01):** phone on 71.6: "much better"; 59-60 fps all race, ghosts at 13-15 s with no hitch (first race confirming the 71.5 fix). User asked whether it's still a valley (outer slopes raised) and for the rails removed + a theme for the track itself: themed barriers, country road, 3 more run-offs (tracks.md). Not phone-tested.
- **71.8 (2026-11-01):** phone on 71.7: "so much better", **scenery left as is for now**. The user's red hit a rival and "reacted as if he had a bubble" with none seen. Log: Nova raised a shield at 40.52, blocked at 40.56 (`use` -> `blocked`, a legal 0.04 s; of 76 AI blocks since build 60, 10 came within 0.5 s, median 2.9 s). The bubble grows over 0.45 s, so it never showed, and a blocked player's shell gave no message. Now the bubble shows whole as it pops (`popT`, `SHIELD_POP` 0.35 s) and the player sees "NAME BLOCKED IT!". AI timing unchanged.
- **Build 72 committed and pushed (c6dc290), live on Pages.** User: Green Valley done, go on to Canyon Run.
- **72.1 (2026-11-02), Canyon Run, not phone-tested, uncommitted.** See tracks.md. 12 bot races each (7 vertical + 5 skilled, same harness), AI resets per race: build 72 1.67; hairpin + sweeper widened and a 6th row 2.55 (11 races, mixed); no widening, 6th row 3.0; no widening, no 6th row 2.08 (shipped; single races range 0-6, so the gap to 72 is within noise). Player resets 0.33 vs 0.33. Stalls 8/27 -> 2/31 rail contacts. Laps about the same (player 42.8 -> 43.8 s, AI 42.6 -> 42.8 s). **Lesson:** compare on the same race mix: an earlier 7-race baseline (1.43) from an older build misled, and a first explanation (widening raises AI speed in the hairpin) did not survive the re-test. AI resets concentrate at the hairpin (idx 600s) and the sweeper (idx 1100s) on every build: a known hotspot, not fixed.
- **First phone race on 72.1 (2026-11-02, canyon, landscape, Medium, 1st place):** user: "does look nice, with some caveats". The session ended before they said which: **ask them first.** Log: **exactly 30 fps from start to end** (worst frame 35-47 ms), at 40-160 draw calls and 185-400k triangles, one 659 ms frame at t=3.3 s. Green Valley held 59-60 fps at up to 274k triangles, so load alone doesn't explain it: a flat 30 whatever the load points to a cap, such as iOS Low Power Mode, but that is a guess. First canyon race with an `fps` log, so no canyon number to compare with. Ask whether Low Power Mode was on; have them race the canyon again and Green Valley right after, same conditions. If the canyon alone stays at 30, look at its terrain (`step` 3.5, Green Valley 4.5) and at `bakeMeshes` for the bridge. 2 rail hits, at idx 610 and 629, both on the left, one with RIGHT held; no player resets, no `inputdrop`.

## Build 80 (2026-11-11): shared
Published: itch.io (https://stevkazt.itch.io/kart-rush, the same files zipped; the user played it there), Playground Arcade (in review), awesome-ai-built-games (issue #148), AI Built Games (its badge is on the How to Play screen: a free listing needs it in the page's HTML; remove it only if the listing goes). Reddit posts are the user's (the browser extension can't open reddit.com); texts were drafted for r/playmygame and r/WebGames. `dev/test.sh` takes `WINDOW=w,h` for bigger shots.

## Build 79 (2026-11-11): ready to share, work stops
User: the game 'is not that fun to play for me but I wanted to see how far I could get with an html game. Which is promising', and asked what to fix before sharing it. Their picks: push 78.15, make the items not read as Mario Kart's, remove the gore option ('it was not fully developed'). Done: docs/systems.md, top. Checked: `ui` upright and sideways, every item fired in a race, no JS errors.

## Build 78.15 (2026-11-05): the bullet off the end of a cut
User: 'a grand bug in my last race with the bullet'. Race log, 78.14 on Temple Run: bullet fired on the ruins road at 50.6 s, the kart stopped at its end (16 km/h at 53.2 s) and fell (reset 'fell', h -12). `bulletGuide` aimed at the cut's last sample, so the kart stopped on it, and with collisions off it slid through the edge. Now the aim runs on past the end onto the main road, and the bullet's lane on a cut is measured on the cut. Probe on Temple Run and Harbour: full speed off the end, no falls. Also checked: Canyon AI resets are the same at 78.14 as at build 78 (14 in 6 races each), so the climb cap didn't cause them.

## Builds 78.13-78.14 (2026-11-03): intro off, the high jump
User: 'something made me jump really high'. Race log, 78.12 on Harbour: `snag` idx 428 (94 -> 14 km/h, end of the Alley), then a reset 1.5 s later, 11 m above the road, upright. The only such reset (flip, h > 4) in 213 races. Gotcha 17. An 80-case sweep nosing into the walls there: 8.8 m before, 1.9 m after (mostly the road rising past the Alley).

## Builds 78.1-78.8 (2026-11-03)
User: 'do the harbor shortcut and work the real road forks and obstacles'. Built, not pushed, not played on a phone: tracks.md 'Forks and obstacles'.

## Builds 77-77.6 (2026-11-03)
Build 77 pushed. User: Deep Shaft's song 'I don't like', tunnels without fades and sideways home good, 'go ahead with moon base'. 77.1-77.6, not pushed: Moon Base (tracks.md) and a new Deep Shaft song (dark bluegrass, A minor, 152 bpm; a song's `lead` is relative to each chord's root, not absolute). Neither heard nor played on a phone at that point. Then the user's verdict: hops 'floaty in a bad way' (low gravity removed, 77.7), dust trail 'worth' it and long enough, Moon Base's song 'did not bother me', Moon Base into the Grand Prix, Test Lab out of the picker (debug menu only).

## Build 76.9 (2026-11-03): the user's answers
Frozen stream: 'does feel worth taking', 'too short though but leave it as is for this track'. Canyon's song and the home landing: better. Grand Prix is now 6 races (Temple Run replaces Spiral Run, Deep Shaft added). Driver tiles show names. Triangle limit dropped: 'nothing tells if we need a limit on that yet'.

## Menus review (2026-11-02, build 74; built as 74.1-74.9, pushed as build 75; docs/ui.md)
User: the Grand Prix button has no context, a casual player wouldn't know what it is; going round the game before a race isn't comfortable; "the settings menu is just painful to use". Screenshots: `dev/shots/b74-22aa8fb-ui-*`. Found on the way: Music / Effects levels, Joystick and Flip were forgotten at every relaunch (their keys were declared after `initControls` ran, and catches hid the error); fixed in 74.4-74.5. Phone verdict: Settings and the other menus "pretty neat", the home screen needed a rework (74.6). Verdict on the new home owed. 74.8 blanked the 3D scene sideways: a `//` comment added mid-line cut off `shift = lobbyShift`, so the camera's offset became NaN, and `Math.abs(NaN - x) > 0.5` is never true, so it stayed; fixed in 74.9, `viewswitch` and `ui` now fail on it. One menu screenshot at 375x667 showed a shield bubble on the kart; the re-run didn't, and the kart's state was clean: watch for it. Open: which tracks the Grand Prix should have, whether Driver tiles should get names after all.

## Build 73 and Deep Shaft (2026-11-02)
- **73, pushed:** 72.14-72.17, incl. the blue shell following whoever leads (`updateBlue` re-picks every frame; it still never targets its owner and fizzles if its target finishes).
- **73.1-73.7 (pushed as build 74): Deep Shaft (`mine`).** User: dark but readable; and "try and have a new track shape, most of them look like a circle with some disturbances", so it's an S folded into a rectangle. Bots, 7 races on 73.3: all finished, 0 JS errors, AI 1.1 resets per race, player 1 in 7 races, 298k triangles at worst. Its song (D minor, 158 bpm, hammer on steel) is unheard. Not in the Grand Prix.
- **First phone verdict: darkness good.** 73.6: the winding house stood across the road just after the line (no collider, you drove through it); the change of light at the mouths made slower and softer. Lesson: scan a new track for props on the road with rays along it.
- **Shape: "it is indeed better". 73.7: the fade removed** (user: it "doesn't fit with the aesthetics of the game"; before that, the 2 s version felt too sudden). Lights constant, darkness painted in, clean edge at the mouths.
- **User's verdict owed:** the song. They don't like Canyon's new song but left it for later.

## First phone feedback on the night's builds (2026-11-02, builds 72.14-72.16, uncommitted)
Plans and lessons drawn from this: track-plans.md.
- **Canyon's 30 fps looks settled:** the first race logged on 72.13 ran 58-60 fps with `idleFps` 60, up to 368k triangles, `pr` 1.75, no `quality` drop. The old 30 fps was very probably a cap (Low Power Mode), but `idleFps` wasn't logged back then, so that isn't proven. Frost, Harbour, Temple and Spiral also held about 60 fps on 72.13.
- **Opening shots "laggy as heck":** the log showed at most one frame over 50 ms in the whole sequence, and the shots draw at most ~193k triangles (Canyon, Frost, Temple), so scenery load wasn't it. The camera was: peak 82 m/s (3x a kart's top speed) and an aim stepped by whole road samples (up to 0.98 deg jump frame to frame on Canyon). Now smooth curves at 24 m/s, 2.2 s a shot (6.6 s total), worst jump 0.055 deg on any track; shots are cut round their middle to the pace. Frames between 20 and 50 ms were never logged, so a new `intro` event records fps, worst, over20, calls, tris: first reading (Frost on 72.15, phone): 60 fps, 396 frames, worst 25 ms, 2 frames over 20 ms. Waiting on the user's verdict on how it looks.
- **Canyon song "too chill and generic":** rewritten as a desert chase at 168 bpm in A harmonic minor (tremolo surf lead, trumpet call, gallop, 3-3-2 stabs, whip). Nobody has heard it. `voice` now gets `bar`.
- **Still to look at:** a one-off 510 ms frame just after GO on the first race (659 ms on 72.1) and 492 ms at the finish; the user kept checking the other tracks.
- **Podium (72.16):** the 2nd and 3rd steps were on the opposite sides from their karts (one floating, one sunk); the blur, wide view and flames of a boosted finish stayed on because only the chase camera eases them. **Frost's ice:** the road now fades tarmac, packed snow, ice over about 30 samples at each end, the lake's ends were pulled in to meet the road, and no grey wear stripes on ice.
- **User's verdict:** the new tracks beat the old ones, Harbour and Temple especially. Wanted next: closed-space and space-themed tracks, and alternative paths (shortcut still unbuilt; waiting for where).
- Quitting from a pause during the shots no longer runs on to a countdown over the menu. `dev/test.sh introcost` = draw cost during the shots.

## The night of 2026-11-02 (builds 72.2-72.13, unattended, committed locally, NOT pushed, NOTHING played on a phone)
User: "work at least 5 tracks", include the recommendations, edit the tracks if needed, music per track, tests in silence, commits fine, don't stop to wait. Caveat on Canyon: the tight curve was "basically a copy" of Green Valley's. Their other caveats were not named. Whether Low Power Mode was on in that 30 fps race was never answered: `idleFps` will settle it.
- **72.2:** `SONGS` in sound.js, one per track; the band speeds up 6% on the last lap. Notes checked in key by script, but **no one has heard them.** Telemetry: `idleFps` per race (45 undrawn frames on the menu: its rate is the cap whatever the scene costs), `js` and `pr` in `fps` events. Auto resolution: idle >= 50 but under 45 fps for 2 windows in a row: pixel ratio -0.25, down to 1.25 at most, for the session (`quality` event). A flat 30 can also be frames just over 16.7 ms, not only a cap.
- **72.3-72.6 Canyon:** the Carousel (table in tracks.md). AI resets gathered at idx 700 with the crest right on the flick out of it (3.2 per race): crest moved to 745 and the exit softened.
- **72.4 Frost, 72.5 Harbour, 72.7 Volcano, 72.10 Temple Run:** tracks.md. Big Flow and Long Flow removed. Temple Run is an extra (Green Valley stays as approved) and isn't in the Grand Prix.
- **72.8-72.9:** opening shots, podium, Grand Prix (ui.md). DEBUG: on over plain http, on the hosted copy after 5 taps on the build label.
- **72.11:** triangles: Harbour 440k -> 287k at worst (window shutters on all ~95 houses cost 40k), Frost 394k -> 318k, Temple 355k -> 317k; coarser terrain. `onRail` allows for the bank: karts leaning on a helix's low rail were reset at 20-50 km/h.
- **72.12-72.13 Volcano:** first run after 72.11 had ~400 resets at the landing from one bot: reset in place over the hole, again and again. Resets now go back before the lip; `airZone` stops the false 'flip' in mid-jump. Widening the landing to 11 was tried in that same run and reverted without being tested on its own.
- **Final check, build 72.13, 12 bot races per track (7 vertical + 5 skilled), all finished, 0 JS errors:**
| Track | player resets / race | AI resets / race | player lap s |
|---|---|---|---|
| Green Valley | 0.75 | 2.42 | 33.0 |
| Canyon Run | 0.33 | 1.17 | 42.9 |
| Frost Peak | 0.17 | 1.42 | 37.5 |
| Harbour Run | 0.17 | 1.92 | 39.1 |
| Spiral Run | 0.92 | 4.00 (worst race 10) | 51.0 |
| Temple Run | 0.08 | 1.50 | 48.2 |
Cost at worst (`dev/test.sh cost`, headless): Green Valley 234k, Canyon 322k measured before its terrain went coarser, Frost 318k, Harbour 287k, Volcano 297k before its coarser terrain, Temple 317k; calls 113-142. Canyon's 322k is what ran at 30 fps on an older layout's 400k: unproven either way.
- **What to check on the phone, in order:** fps on Canyon and Green Valley (`idleFps`); the songs (taste, volume against the engines); does the Carousel still feel like a copy; the Summit, Yard and pyramid; the volcano jump (Spiral is the weakest track in the bots); opening shots and podium: too long?; the Grand Prix button in the menus.
- **Known rough spots:** the pyramid's top is out of frame close up in landscape (only the far view shows it); points in a Grand Prix use the places when NEXT RACE is tapped, so a rival still racing counts at its current place; AI 'rail' resets remain the commonest on every track; AI resets on the volcano are about double the others'.

## Where things stand (2026-11-02): everything not done yet
**Build state:** build 72 is pushed and live. 72.2-72.13 are local commits; 72.14-72.16 are uncommitted in the working tree. To ship: bump `sw.js` VERSION and `VERSION_N`, push (only when asked).

**Tracks:** see 'The night of 2026-11-02' above and tracks.md. Next: track-plans.md.

**Ideas raised, not executed:**
- **Shortcuts / alternate routes (the user wants tracks that aren't "just a simple track"):** no track has any today. Not designed yet. Open questions: the track is one closed spline (`nearestTrackIndex`, progress, lap counting, WRONG WAY, minimap, AI line all assume it). Cheapest first step: a shortcut that rejoins soon, as a second road section outside the main spline, players only (AIs stay on the line), behind a grass or jump risk, with its own colliders; progress must not break while on it. Run-offs today are only on the outside of bends precisely so they are NOT shortcuts. Asked the user where (2026-11-02): no answer yet, see track-plans.md.
- Other design variety: real road forks, obstacles in the road (AIs can't avoid statics today), a cup / championship across the tracks, track specialists and rivalries (older list above).
- Run-offs on hilly tracks: no ground beside the road there (only a floor 8 m down), so it needs ground colliders first. Canyon has none for this reason.

**Before a wider release (raised in the ship review, 2026-10-25):**
- Medium and Hard have few races; play them on the real tracks.
- Have someone else install from the public URL from scratch (name + age, offline, home-screen icon). The hosted copy sends no telemetry, so other players' races can't be seen.
- Gore is gated by a self-declared age (13+) and off by default: fine among friends, revisit for a store or a young audience.

**Known small issues, left alone:**
- Steering lost during a boost: two real causes fixed (rail seams, pinned on a rail), but a system-dropped button is unproven: check `inputdrop` and `steer` if the user reports it again.
- ~275 ms frame at the first START tap (`sound.unlock`, once per launch, before the countdown).
- The tyre-wear ribbon has a slightly uneven edge in tight corners (`line` isn't smooth there).
- The user once felt something slow near the end of a race on 71.3: nothing in that log; the `fps` log now exists for it.
- The Mac's LAN IP changes (.38 -> .25 on 2026-11-01): a new IP means a fresh profile on the phone and a dead home-screen icon.

- **76.5-76.8: the home screen's landing "kinda lags" (user, on the phone).** Not load: since 72.2 the `idleFps` check drew nothing and stepped no physics for 45 frames (about 0.75 s at 60 fps), starting 5 frames into every arrival on the menu, so the kart hung in mid-drop. 76.5 moved it behind the splash after the boot, but the splash then redrew in the laid-out page (user: "a different loading screen"). 76.6 runs it first thing in `main.js`, before the page is touched: one splash, about 0.75 s longer. `dev/test.sh menuland` counts frames with no draw while the kart lands, and the splash's page states. Trade-off: a frame rate cap switched on mid-session (Low Power Mode) isn't noticed until the next launch, so a capped race could lower the resolution for that session.

## Open items as of 2026-11-11 (moved from CLAUDE.md)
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
