---
name: "temnye-zemli-dev"
description: "Рабочий процесс игры «Тёмные Земли»: как менять код, тестировать, публиковать артефакт и заливать на GitHub. Use for any change to the Тёмные Земли game."
---

# «Тёмные Земли» development workflow

Mobile browser RPG in the spirit of Mobitva. Talk to the user in Russian, as a colleague: give an opinion, argue when something is a bad idea, never just agree. Never remove a feature unless the user asks; change or add instead.

## Where things live

- Live game: Claude artifact titled «Тёмные Земли» (find it with list_artifacts; check its current version with list_files before publishing, another session may have published).
- GitHub: dmhalchyk-dev/temnye-zemli (public, GitHub Pages from main, root). Files: index.html (whole game), sw.js, manifest.json, icon.svg, README.md.
- index.html is one file; the game script is wrapped in a block, so its consts are not on window. For tests, inject code into a copy just before that block's closing brace.

## Making a change

1. Back up index.html before a big change.
2. Edit with exact string replacements that assert the match count (a small Python helper that fails if the old text is not found exactly once). Data tables are defined in order; anything that runs at load time (item generators) must not call helpers defined later (const TDZ errors kill the whole script).
3. Syntax check: extract the last script tag and run node --check on it.
4. Read progress.md in the repo first. Use `window.render_game_to_text()` for state checks. Run the Playwright regression scripts (new hero flow, fights to the end, dungeon to floor 5, arena, wheel, forge, bag, quests tab, dailies, weekly boss, save code export/import). Zero page errors is the bar.
5. For any numbers change, run the balance simulator (see browser-rpg-balance) and report before/after.
6. Before shipping, run the browser-game-playtest checklist (360x640 and other viewports, errors, frame times).
7. For any visual change, take screenshots (hero in several gear sets, fights in several locations, mid-animation frames) and look at them.

## Shipping

1. Bump the cache version string in sw.js (tz-vNN) on every release, otherwise installed apps keep the old version.
2. Publish the artifact with mode patch and the current base_version (index.html and sw.js).
3. If the user wants GitHub updated, copy the files into the repo, commit with a clear message, push to main.
4. After every update give the user the GitHub link: https://dmhalchyk-dev.github.io/temnye-zemli/ (and the repo link if files changed). The installed app updates itself on next open; a fight in progress finishes first.
5. Update progress.md in the repo: version line, what was verified, open issues.

## Design rules already agreed

- Flat stat points, not percentages, in everything the player sees.
- Class is decided by equipped gear (weapon 2 points, off-hand, helm, body 1 each). Triangle: Берсерк > Страж > Тень > Берсерк.
- Boots and amulets carry class tags and class-matching stats; sets are same class and same tier.
- Diamonds are rare but drop; 1 diamond = 100 gold is the user's decision.
- No punishing failure: losing costs a little copper, never items.
- Style reference: storybook illustration - warm ink outlines, stocky proportions, three-quarter faces, straps, pouches, potion flask, ragged cloak.