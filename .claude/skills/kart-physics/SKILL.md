---
name: kart-physics
description: Hard-won Kart Rush physics, steering, rails, camera and iOS gotchas. Use before changing driving, physics, AI, collisions, tracks, rendering or touch controls.
---

# Hard-won gotchas (don't regress these)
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
