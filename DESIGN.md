# Canopy Quest — Design Doc

A smooth-cartoon jungle adventure platformer for Android. Run, jump and swing on vines through hand-designed levels to bring the scattered Sun Stones home.

- **Store title:** Canopy Quest: Jungle Adventure
- **Platform:** Android (via Capacitor). Also playable in any browser.
- **Business model:** fair freemium, no ads (see section 9).
- **Audience:** general (Everyone rating target).

## 1. Originality rules

Jungle platformers are a broad genre. We use only the common mechanics (running, jumping, vine swinging, hazards, collectibles) and build our own identity:

- Original hero, world, story, art and sound. Nothing from any existing game: no names, characters, screen layouts, sprites or music.
- Store copy describes it as a "jungle adventure platformer".

## 2. Story & hero

**Juno**, a young explorer with a big yellow backpack, green scarf and a little lantern, finds an old map. It leads through the Emerald Wilds to a sleepy temple that needs its **Sun Stones** back to wake up and bring the sun back to the valley.

- Round, friendly shapes; squash-and-stretch animation (bouncy run, stretchy jump, wobble on landing).
- Expressions: happy idle blink, worried look near edges, "oof" squish when hurt.
- Cartoon action, no blood: Juno bounces on critters or hits them with her throwing knives, which knocks them out in a "poof" (they reappear later). Jaguars take two knife hits; snapping plants can't be hit.

## 3. Worlds (v1.0: 5 worlds × 5 levels = 25 levels)

| World | Theme | New ideas |
|---|---|---|
| 1. Emerald Canopy | Treetops, sunny | Basic run/jump, vines, bouncy mushrooms (tutorial) |
| 2. Muddy Marsh | Swamp, fog | Sinking logs, quicksand that opens and closes, hopping frogs |
| 3. Waterfall Gorge | Rivers, cliffs | Vine swings over rapids, slippery rocks, rising water |
| 4. Sunstone Temple | Ruins | Rolling stone balls, crumbling floors, pressure-plate doors |
| 5. Glowcave | Underground | Dark rooms lit by Juno's lantern, glowing crystals, bats |

Each world ends with a gentle "guardian" challenge level (a chase or puzzle, not a fight), e.g. outrunning a rolling boulder.

## 4. Core gameplay

### Movement
- **Run:** smooth acceleration and friction.
- **Jump:** variable height (hold for higher), coyote time (~100 ms after leaving a ledge), jump buffering (~120 ms before landing).
- **Vines:** jump into a vine to grab it; swing with momentum (pendulum physics); climb up and down (climbing up speeds the swing); hold down at the bottom to drop off; jump to release with the swing's speed.
- **Ledge forgiveness:** small corner correction so near-miss jumps don't snag on edges.
- **Water:** shallow water slows; deep water floats Juno back to the last safe spot (one heart lost).

### Hazards & critters
- Snapping plants (timed), rolling stones, swinging logs, falling rocks, spikes made of thorns.
- Snakes and crabs that patrol; bats that swoop in caves. Bouncing on top sends them away.
- **Jaguars** guard a patch of ground: they crouch (eyes flare, growl) and then pounce.
- **Leopards** lurk on ledges and drop onto Juno when she passes below, then hunt on the ground.
- **Monkeys** sit on branches and throw coconuts in an arc after a wind-up.
- **Visual language:** threats are dark with red (glowing red eyes, red aura, spikes); rewards glow gold; helpful things (bounce mushrooms) glow teal.

### Health & checkpoints
- **3 hearts** per level; fruit hearts refill one.
- **Totem checkpoints** light up when passed.
- Losing all hearts restarts at the last checkpoint, not the level start. No game-over screen, no lives counter.

### Collectibles
- **Fruit** (points, 100 fruit = extra heart container for the level).
- **3 Sun Stones** hidden per level (off the main path).
- **Map piece** at the end of each level.

### Stars per level
1. Finish the level.
2. Find all 3 Sun Stones.
3. Beat the target time.

## 5. Controls

### Touch (phone)
- Bottom-left: ◀ ▶ buttons (large, slightly transparent).
- Bottom-right: big **Jump** button. Holding jump near a vine grabs it.
- Optional: swipe-free "one thumb" mode later.

### Keyboard (browser)
- ← → or A / D to move; Space, ↑ or W to jump; Esc / P to pause.

## 6. Look & feel

- **Smooth cartoon** art drawn in code (canvas paths, gradients), no image files needed.
- **Parallax layers:** sky, distant hills, mid jungle, play layer, foreground leaves.
- **Life:** fireflies, falling leaves, dust puffs on landing, splashes in water, glints on Sun Stones.
- **Palette per world:** green/gold (Canopy), olive/teal fog (Marsh), blue/white spray (Gorge), sandstone/amber (Temple), violet/cyan glow (Cave).
- **Camera:** smooth follow with look-ahead in the running direction; small vertical dead zone.
- **Reduce motion** setting: no screen shake, fewer particles.

### Sound (original, synthesized like our other games)
- Footsteps, jump "boing", vine creak, splash, fruit "pop", Sun Stone chime, checkpoint gong.
- Optional gentle ambience per world (birds, frogs, dripping cave).

## 7. Screens

- **Title:** Juno on a branch, "Canopy Quest" wordmark, Play / Worlds / Settings.
- **World map:** an illustrated path through the 5 worlds with level nodes and stars.
- **Game HUD:** hearts, fruit count, Sun Stones found (3 slots), pause button, timer (small).
- **Pause:** Resume, Restart level, Settings, Quit to map.
- **Level complete:** stars, time, fruit, Sun Stones found, Next / Replay.
- **Settings:** sound, music/ambience, vibration, button size and opacity, reduce motion.

## 8. Tech plan

- **Single `index.html`**, canvas + plain JavaScript, no build step (same setup as Tsunami and Tube Tonic).
- **Fixed-timestep physics** (60 Hz) with rendering interpolated, so jumps feel the same on every phone.
- **Tile-based collision** (grid of solid tiles + slopes later) with entity hitboxes.
- **Levels as data:** compact text/JSON maps (tiles, entities, vines, checkpoints) inside the file, easy to edit and add.
- **Capacitor 8** Android wrapper, same as Tube Tonic: app ID `com.aiconnector99.canopyquest`, haptics, back button, landscape lock.
- **Orientation:** landscape (platformers need horizontal view).
- **GitHub Actions:** debug APK on every push; signed release AAB on tags. **GitHub Pages:** web version + privacy policy.

## 9. Business model: fair freemium (no ads)

- Worlds 1–2 free (10 levels).
- **Full Adventure** one-time unlock (~$2.99): worlds 3–5 and future worlds.
- Optional cosmetic outfits for Juno (~$0.99): rain poncho, pirate hat, space suit.
- Nothing that makes the game easier is sold. No lives, energy or timers.
- Purchases via RevenueCat + Google Play Billing (same plan as Tube Tonic).
- The free worlds are a complete, polished experience on their own, not a cut-down demo.
- Restore purchases in Settings; the web version shows "Available in the Android app" in the shop.

## 10. Build order

1. **v0.1 — Feel test:** one level in the browser: run, jump, vines, a few hazards, checkpoints. Tune until it feels great.
2. **v0.2 — World 1:** 5 levels, collectibles, stars, title and world map, saving. *(Done: 1-1 Emerald Canopy, 1-2 Monkey Grove, 1-3 Mushroom Hollow, 1-4 Jaguar Ridge, 1-5 Sunfall Summit. Every level is checked with a reachability checker that replays jumps, vine swings and mushroom bounces with the real physics.)*
3. **v0.3 — Android test build:** Capacitor, icon, landscape, touch buttons tuned on a real phone.
4. **v0.4 — Worlds 2–3:** marsh and gorge mechanics.
5. **v0.5 — Worlds 4–5:** temple and cave mechanics, guardian levels.
6. **v0.6 — Polish:** sound, ambience, effects, accessibility settings.
7. **v0.7 — Shop:** Full Adventure unlock and outfits via RevenueCat, restore purchases, test purchases.
8. **v1.0 — Store release.**

## 11. Decisions & open questions

**Decided:** fair freemium with no ads (section 9); Juno the explorer is the hero.

**Open:**

- Level count for v1.0: 25 levels, or start smaller (World 1 only) and grow with updates?
