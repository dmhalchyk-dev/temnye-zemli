---
name: "browser-rpg-balance"
description: "Баланс и экономика пошаговой браузерной RPG: классы, мобы, опыт, деньги, комплекты. Use when tuning stats, classes, XP, loot or economy and proving it with a simulation."
---

# Browser RPG balance

Design numbers from target outcomes, then prove them with a simulation before anyone plays. Never tune by feel alone and never report a balance change without a before/after table.

Sources this distils (read for depth): gamedev-skills/awesome-gamedev-agent-skills `skills/genres/rpg` (Apache-2.0), Donchitos/Claude-Code-Game-Studios `.claude/skills/balance-check`.

## Targets (agree with the user, then hold them)

- Pacing: first levels 5-8 fights each, rising to about 12-18 near the cap. Quests and dailies carry part of the XP so the critical path keeps the player at content level.
- Same-level normal enemy: player wins 90-100% and ends with 40-70% HP early, 30-50% late. Bosses are harder but beatable with potions.
- Class triangle (rock-paper-scissors): the favoured class wins 60-80%, never 95-100%. Mirror matches about 50%. Check at several levels (2, 5, 10, cap), because flat per-level bonuses drift apart late.
- Weekly or raid bosses: a geared same-level player wins about 50-80% with potions.

## Workflow

1. Read the existing formulas: stat sheet builder, damage resolution, enemy stat generator, item generators, XP curve, reward functions. Keep the project's names.
2. Build a simulator that reuses the game's own functions (stat builder, strike/damage function, enemy generator) instead of re-implementing them. If the game's script is block-scoped, inject the simulator into a copy of the HTML just before the closing brace of that block and run it headless (Playwright). Build heroes the way a real player would (current-tier class gear, sensible stat spread including some vitality).
3. Print one table per level: win%, HP left %, turns, for each class vs each enemy archetype and each class vs each class. Use 300-600 runs per cell; differences under about 5 points are noise.
4. Change one lever at a time, rerun, keep a log of what each lever did. Prefer levers that touch only the broken interaction.
5. Re-run the whole table after any new system (sets, talents, new tiers) - new bonuses often break the triangle silently.

## Rules that hold up

- Triangle axes are sacred: if class A's counter to B is accuracy vs dodge, do not hand B extra dodge or A extra accuracy through sets, amulets or talents. Give such systems neutral stats (vitality, armor, small effects) instead.
- Flat per-level class bonuses (e.g. accuracy -(4+L)) grow apart late; cap them (min(L, 8)) or scale both sides.
- Enemy scaling past the original cap: use an effective level (e.g. 10 + (L-10)*0.75) for combat stats while keeping full level for XP and money.
- Subtractive armor (dmg - armor/3) can zero out low-damage classes; give them armor-ignoring crits or a ratio formula.
- Dodge needs a hard cap; class-specific caps are a clean lever.
- Set bonuses: 3 pieces small, full set bigger; every class's set should have similar piece counts and cost, or the cheaper set dominates.

## Economy checklist

- List every faucet (mob drops, quests, dungeons, dailies, wheel, weekly boss, exchange) and every sink (gear, forge, scrolls, respec, potions, death penalty) with amounts per level.
- Compare total income per level with the cost of that level's gear set; income should cover gear plus some forging, not everything twice.
- Death penalties: cap them (percent and absolute) so saving money is never punished.
- Exchange rates between currencies (e.g. premium to gold) are the user's design decision; flag their impact, do not change them silently.

## Tests to keep

- Every item and set: exists, right class, right tier, same level requirement within a set, bonus at 2/3/full pieces is exactly as specified, mixed tiers and foreign-class pieces do not count, upgraded items stay in the set.
- Equip then unequip returns derived stats exactly.
- Report: table of outliers, the fix, and the before/after numbers. Say plainly which matchups remain off target.