---
name: "browser-game-feel"
description: "Анимация и «сочность» боя в браузерной игре на SVG и Web Animations: удары, отдача, тряска, хит-стоп. Use when combat or UI feels flat, stiff or weightless."
---

# Browser game feel (SVG + Web Animations API)

Feedback sells an action: several small, brief, exaggerated responses fired together on one event. Juice never changes game logic, it only decorates it.

Sources this distils (read for depth): gamedev-skills/awesome-gamedev-agent-skills `skills/disciplines/game-feel` and `skills/disciplines/game-ui-ux` (Apache-2.0).

## Tiers (fire one bundle per event so effects stay proportional)

| Tier | Shake | Hit-stop | Particles | Extras | Events |
|---|---|---|---|---|---|
| small | none or tiny | none | 0-4 | tick sound | button, coin, block |
| medium | light | 50-80 ms | 6-12 | flash, number pop | normal hit |
| large | strong | 100-150 ms | 14-40 | camera zoom, big number | crit, boss hit, death |

## Character rigs

- Build characters as nested SVG groups per joint (upper arm > forearm > weapon, thigh > shin > boot) with transform-box: view-box and an explicit transform-origin at the joint.
- Put a static pose (stance) on a wrapper group and animate the inner joint group, so animations add on top of the stance and return to it.
- Animate with element.animate() keyframes; rotate joints, translate/scale the whole figure. Keep a helper that builds rotate keyframes from [angle, offset] pairs.

## Principles to apply on every attack

1. Anticipation: wind-up opposite to the strike (step back, squash scale(1.05, .93)).
2. Stretch on the lunge, squash on impact, small overshoot on recovery.
3. Follow-through and overlapping action: cape, head and off-hand lag behind the body.
4. Arcs depend on the target zone (head high, legs low with a deeper knee bend).
5. Hit reactions match the zone: head snaps back, chest knocked back, belly doubles over, legs buckle.
6. Idle life: blinking, breathing weight shift, occasional look-around or weapon twirl on a timer, never while an action plays.
7. Entrances, victory poses and deaths with a bounce sell the start and end of a fight.

## Gotchas

- Hit-stop must end even when hits overlap: only the newest stop restores normal speed.
- Shake the camera wrapper, never the HUD; keep HUD outside the shaking element.
- Every effect must snap back to its rest value; drifting transforms stop reading as feedback.
- Do not block input during feedback longer than about 150 ms; let the player pick the next move during intros.
- Respect prefers-reduced-motion: shorter durations, no shake, no flashes.
- Bright full-screen flashes: at most 3 per second.
- Long names and big numbers must fit narrow phone screens; shrink font instead of truncating.

## Verify

Capture frames mid-animation headless (Playwright screenshots at 250 ms steps) and look at them: pose reads, nothing detaches at joints, rest pose restored, no console errors.