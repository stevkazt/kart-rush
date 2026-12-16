# Kart Rush — handoff notes

Mobile-first 3D kart racer (Mario Kart style). Vanilla JS + Three.js 0.160 + cannon-es 0.20, both from
jsDelivr via the import map in `index.html`. No build step. The user plays it on an iPhone as a home-screen app **served from the Mac's LAN server** (`http://<LAN IP>:8000`), so local edits are live on the phone after a relaunch; merging into `main` deploys, so unapproved work stays on its own branch.

## Run
```bash
cd kart-racer && python3 dev/serve.py 8000   # http.server + Cache-Control: no-store (plain http.server let iOS keep stale copies)
# phone (same Wi-Fi): http://<mac LAN IP>:8000   ->  ipconfig getifaddr en0
```
Race telemetry (the best data source; analyse the user's real races before running headless ones): skill `test-game`.

**Hosted (2026-10-15):** public repo `github.com/stevkazt/kart-rush`, GitHub Pages from `main` /,
live at https://stevkazt.github.io/kart-rush/. **Deploy = a merge to `main`** (Pages rebuilds in ~1 min); bump `VERSION`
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
- `dev/test.sh`: headless Chrome regression tests (skill `test-game`).

## Where things stand
- The user stopped work on this game after build 79 (pushed and live, 2026-11-11): 'not that fun to play for me'. Open items, owed verdicts and ideas: end of `docs/history.md`.
- **Version label:** the title screen shows `build <VERSION_N>` (main.js). Main number = `sw.js` VERSION; bump the sub-build (`64.1` -> `64.2`) with every change, so the user can confirm which version their phone runs.
- The user's rules: don't retune steering; AI personalities are fixed per name; drivers are looks only for the player; only approved work goes to `main`. Run headless physics only when asked or when the change touches physics, always muted. No touch or feel check is possible here: ask the user.
- Scenery must stay cheap: batch it with `propBatch`, check `dev/test.sh cost`; the user wants landmarks, not more trees.

## Skills
- `kart-physics`: read before touching driving, physics, AI, rails, tracks, rendering or touch controls.
- `test-game`: headless tests, screenshots, race telemetry.

## Branch and pull request (always)
- Work on a `type/short-topic` branch (e.g. `fix/menu-button`) and open a pull request into `main`. Never push to `main` and never merge: Johann merges every PR by hand.
- Commits and PR titles read `type: short description`, in English. Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `style`, `perf`.
- PR description in plain, non-technical English: "What changed and why", "How to check", "Risky or needs your action" ("Nothing" if none).
- Commit and push after every checked change. Never commit secrets; never force-push or rewrite `main` without Johann's OK.
- Merging deploys the site.
