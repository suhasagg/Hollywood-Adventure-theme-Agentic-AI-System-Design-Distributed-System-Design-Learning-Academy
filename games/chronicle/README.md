# Riftwalkers: Chronicle of the Six Relics

An offline, browser-based exploration RPG and AI engineering training game. Reuses the Repo Quest articulated human and Sonic-inspired meshes, private reference artwork, and 36-mission curriculum. Six new procedural 3D worlds, 18 exploration relics, 30 training guardians, variable bridge positions, hazard damage, checkpoints, mission shrines, six architecture challenges, repository codex, simulations and progress tracking.

## Launch
Open `Play.html` in Chrome or Edge. No server, network or credentials needed. Alternatively serve this directory with `python -m http.server 8000` and open `http://localhost:8000/` to use the modular source. `python build.py` regenerates the standalone file. The game uses WebGL2 where available and a CPU canvas 3D fallback otherwise. The fallback is stylized and can run slowly on modest devices.

## Game modes
- Begin Adventure: normal campaign; complete six lessons (3/3 each) and the architecture boss to unlock the next realm in Mission Control. Collect all three gold relics in a realm, then collect the knowledge shard with E and activate the portal with E for physical progression. Cross channels on wooden bridges; stepping into an unsafe channel costs 12 vitality and returns you to a bank. Relics replenish vitality and energy. Combat is optional but nearby guardians may engage.
- Explore Freely: click the start/pause menu button and choose any realm from Mission Control. No mastery is granted simply for traveling. Toggle the same option off in the pause menu to return to campaign gating. If currently in a locked realm, travel to an unlocked realm through the atlas.
- Browser storage retains lesson and relic progress under Chronicle-specific keys when available. This version does not modify the earlier Repo Quest save. Exploration mode is session-only.

## Controls
WASD / arrows move; Shift sprint; Space jump; Q/R rotate; right mouse drag rotates; E interact; F/left click attack; X special ability; 1–4 switch characters; C close-up; M mission control; Esc menu. Gold minimap dots: relics; cyan dots: lesson shrines; red dots: enemies; bridge markings show safe channel crossings.

## Worlds
1. Emerald Shipwreck — LangGraph and orchestration
2. Mushroom Wilds — retrieval and memory
3. Copper Canyon — tools, MCP, A2A
4. Scarlet Temple — durable execution and infrastructure
5. Moonkeep Castle — security and governance
6. Crystal Hollow — DeFAI and applied agents

## Source and testing
`game.js` contains renderer, meshes, environments, movement, relics, hazards and UI. `curriculum.js` contains inherited repo-grounded course content; `repo-coverage.json` maps related repositories (not an exhaustive source audit). `assets/` contains the previously provided reference artwork. Private learning use; obtain appropriate rights before public distribution. Characters are stylized articulated models, not photorealistic scans. Labs are deterministic educational simulations.

`test_chronicle.py` exercises normal lock, first lesson, all six free-travel transitions, and a few actual software-rendered frames using a Playwright page harness. `test_adventure.py` injects test-only position control to verify movement, collection of all 18 relics, hazard damage and safe bridge behavior in each realm. Node syntax checks passed. Complete continuous gameplay, local-file launch and hardware-accelerated rendering were not verified in the test environment. Tests require Playwright and Chromium; game itself has no such dependency.
