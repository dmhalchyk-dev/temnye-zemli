---
name: browser-game-playtest
description: Плейтест и QA браузерной игры на телефоне: экраны, размеры, состояние, ошибки, производительность. Use after any change to a browser game to verify it like a player before shipping.
---

# Browser game playtest

Test the game the way a player meets it, on phone-sized screens, and machine-check it. Treat screenshots as the source of truth: if something is not visible in the screenshot, it is broken.

Sources this distils (read for depth): openai/plugins `game-studio/skills/game-playtest` and its `references/playtest-checklist.md`; `develop-web-game` (OpenAI, Apache-2.0, mirrored in davila7/claude-code-templates); gamedev-skills/awesome-gamedev-agent-skills `performance-optimization` and `save-systems` (Apache-2.0).

## Loop for every change

Implement small, then act, pause, observe, adjust. One change per loop.

1. Expose a read-only state hook: `window.render_game_to_text()` returning concise JSON (screen, hero, fight, timers, flags). Tests assert on it instead of scraping the DOM.
2. Drive the game with Playwright: start from a seeded save in localStorage, click the real buttons, wait for animations to settle, read the state hook.
3. Exercise every main verb end to end (cause, intermediate states, outcome): attack until a fight ends both as a win and as a loss, buy, equip, unequip, sell, upgrade, claim quests, open and close overlays.
4. Fail on any page error or console error; fix the first new one before anything else.
5. Keep a `progress.md`: original request at the top, what changed, what was verified, open issues for the next session.

## Checklist

- First screen is useful; main actions are obvious and reachable without scrolling during a fight.
- Viewports: 360x640, 375x667, 390x844 portrait, and one landscape. No horizontal scroll; nothing important clipped; long names shrink instead of truncating.
- HUD readable over the scene; the central playfield stays clear; overlays close by button and by tapping outside.
- Win, loss, flee and recovery flows all return to a sane screen.
- Reduced motion: the in-game switch and the OS setting both stop shakes, flashes and loops.
- Safe areas: content clear of notches and the home bar in the installed app.
- Saves: versioned, backed up, plain data; an imported code with garbage fails politely; nothing saves an inconsistent mid-fight state.
- Updates: the installed app picks up a new release without a double restart (service worker fetches fresh files with cache: 'reload', reloads outside fights).

## Performance

- Measure frame times with requestAnimationFrame deltas during the heaviest moment (a strike with effects) at CPU throttling x1, x4 and x6. Target: median 16.7 ms at x4.
- SVG filters, blur and many simultaneous animations are the usual cost; compare with the filter removed before optimizing anything else.
- Ask for a 15-minute session on a real phone if heat or throttling is suspected.

## Reporting

Lead with findings in severity order. For each: what the player sees, how to reproduce, why it matters, which part owns it (logic, render, interface, data). Then list what was verified and what was not.
