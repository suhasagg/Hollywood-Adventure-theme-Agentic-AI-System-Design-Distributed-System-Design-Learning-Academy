# 🎬 Hollywood Adventure AI Academy

### A cinematic, interactive learning universe for System Design, Generative AI and Agentic AI Engineering

**Three playable games · 15 procedural 3D realms · 54 distinct missions · 162 core questions · 15 architecture challenges across the campaigns**

[Quick start](#quick-start) · [Game collection](#game-collection) · [Curriculum](#curriculum-atlas) · [Features](#learning-and-gameplay-features) · [Architecture](#technical-architecture) · [Deployment](#github-and-github-pages) · [Testing](#testing-and-limitations)

![Academy launcher](docs/screenshots/launcher.png)

Hollywood Adventure AI Academy transforms system-design interview preparation and advanced AI engineering into an adventure RPG. Instead of memorizing isolated definitions, explore virtual worlds, complete engineering missions, build architectures in the correct order, investigate failure modes and apply what you learn to realistic product scenarios. The suite combines three previously developed Riftwalkers games in one navigable, offline-first code repository.

The intended audience includes aspiring AI engineers, senior software engineers, staff/principal engineers and solution architects. It is a practice aid, not a certification or a guarantee of interview performance. The environments and characters are stylized, procedural 3D graphics inspired by cinematic adventure themes; this is an independent educational project, not an officially licensed Hollywood product.

## Quick start

**No API keys, npm install, model downloads, GPU requirement or cloud account.**

1. Download or clone this repository and extract it if necessary.
2. Open the root `index.html` in a modern desktop browser (Chrome or Edge recommended).
3. Select a campaign and click **Play**. Each `Play.html` is an independent, fully bundled offline game.
4. In a game, click **Start** / **Begin Adventure**, then use `M` to open Mission Control or explore in third person using WASD.
5. Return to the launcher with the browser Back button, or reopen root `index.html`.

For a more reliable browser storage origin and modular source development, start a local server from the repository root:

```bash
python -m http.server 8000
```

Visit [http://localhost:8000](http://localhost:8000). Progress is stored locally when the browser allows it; serving the game and opening local files can have different storage origins. No cross-device synchronization is implemented.

### Direct play links (relative to this repository)

| Campaign | Offline build | Game-specific manual |
|---|---|---|
| Architect Academy | [Play.html](games/architect-academy/Play.html) | [Guide](games/architect-academy/README.md) |
| Repo Quest | [Play.html](games/repo-quest/Play.html) | [Guide](games/repo-quest/README.md) |
| Chronicle of the Six Relics | [Play.html](games/chronicle/Play.html) | [Guide](games/chronicle/README.md) |

GitHub's repository file viewer displays HTML source rather than executing it. Download the files or serve them with a local web server. GitHub Pages is optional after checking rights to the supplied media.

## Game collection

| Feature | Architect Academy | Repo Quest | Chronicle |
|---|---|---|---|
| Primary goal | Foundations to advanced AI system design | Apply concepts from the AI portfolio | Adventure-based repetition and exploration |
| 3D worlds | 3 | 6 | 6 |
| Learning missions | 18 | 36 | 36 (reused curriculum) |
| Questions | 54 | 108 | 108 (reused curriculum) |
| Architecture bosses | 3 | 6 | 6 |
| Character roster | 4 | 4 | 4 |
| Repository codex | — | Yes | Yes |
| What-if simulations | 3 | 4 | 4 |
| Hidden adventure relics | — | — | 18 |
| Free exploration of locked worlds | — | — | Yes |
| Maximum learning XP | 2,550 | 5,100 | 5,100 |

Counts describe the existing games, not separate certifications. There are **90 mission instances / 270 question instances** across the three campaigns, including the repeated Repo Quest course in Chronicle; **54 core mission definitions / 162 question definitions** across the two course collections. Some topics overlap between the foundations and portfolio courses. Each game tracks its own mastery and save state.

### 01 — Riftwalkers: Architect Academy

![Actual Architect Academy gameplay](docs/screenshots/architect.png)

Enter three progressively advanced learning realms: a futuristic distributed-systems city, a jungle sanctuary for LLM/RAG engineering and a desert command center for autonomous agents. Each realm offers six missions, concept explanations, architecture paths, trade-offs, three-question assessments and a capstone architecture puzzle.

**What you learn:** clarify functional/nonfunctional requirements, estimate traffic and error budgets, design stateless services, reason about cache consistency, choose data models and partitions, handle asynchronous failures, ground LLM answers and construct controlled agent workflows.

**Capstones:** flash-sale ordering system, secure enterprise RAG assistant and autonomous purchasing workflow. Use the laboratories to vary capacity, token consumption and agent execution behavior. A mock-interview report helps organize further practice.

### 02 — Riftwalkers: Repo Quest

![Actual Repo Quest gameplay](docs/screenshots/repo-quest.png)

Explore six specialist worlds representing the engineering patterns of the [suhasagg AI portfolio](https://github.com/suhasagg). Missions combine system-design theory with project-specific references and code-reading examples. A searchable Repository Codex maps concepts to related repositories. Learn how to move beyond a simple chatbot into robust, tool-using, stateful and governed AI systems.

**What you learn:** LangGraph orchestration, reducers, Send/Command, specialist graphs, evaluator loops, knowledge provenance, memory lifecycle, MCP/A2A, model gateways, durable execution, zero trust, behavior monitoring and safe blockchain proposals.

The included [source map](games/repo-quest/repo-coverage.json) lists 87 related repositories. Twelve had documentation/source reviewed during the original course development; other mappings are thematic and do not imply that every feature is implemented in every mapped project. The codex links to the original projects rather than bundling their entire source trees.

### 03 — Riftwalkers: Chronicle of the Six Relics

![Actual Chronicle gameplay](docs/screenshots/chronicle.png)

A more exploration-heavy retelling of the Repo Quest curriculum. Visit tropical shipwrecks, mushroom forests, desert railways, autumn temples, moonlit castles and crystal caverns. Recover three hidden relics per realm, cross dangerous channels on bridges, restore vitality and confront training guardians. Both game modes keep the educational layer intact.

- **Adventure Campaign:** master six lessons and the architecture boss to unlock the next realm in Mission Control. For physical portal progression, recover all three relics, collect the knowledge shard and interact with the portal.
- **Explore Freely:** visit any of the six realms without unlocking them first. Free travel does not award lesson mastery. Toggle exploration mode off from the pause menu to resume normal progression.
- **Relic hunts:** 18 hidden relics across all worlds; collect with `E` when nearby.
- **Guardians:** 30 enemies across the campaign; combat is optional for learning progression, although nearby enemies may engage.
- **Hazards:** cross via wooden bridges. Unsafe channel crossings cost vitality and return the character to the bank.

## Curriculum atlas

### Foundations: normal system design and generative AI

| Realm | Main topics | Practice outcome |
|---|---|---|
| Distributed Systems Citadel | Requirements, capacity, load balancing, cache-aside, data modeling, indexing, sharding, replication, Kafka, idempotency, resilience, observability | Explain how a high-throughput platform scales and fails safely |
| LLM & RAG Sanctuary | Prompts, model serving, embeddings, chunking, hybrid retrieval, reranking, evaluation, latency, security, token cost | Design a grounded retrieval pipeline with measurable quality and cost |
| Agentic AI Command | Tool loops, LangGraph state, checkpoints, supervisors, specialist subgraphs, evaluators, MCP, memory, approvals | Build a bounded autonomous workflow with safety and recovery |

### Portfolio: applied agentic AI engineering

Repo Quest and Chronicle present the same six groups of concepts in different environments:

| Group | Repo Quest | Chronicle | Topics |
|---|---|---|---|
| Orchestration | Orbital Nexus | Emerald Shipwreck | Typed state, reducers, fan-out/join, evaluator retry, interrupt/resume, domain graphs, workflow planning |
| Knowledge | Frozen Archive | Mushroom Wilds | Embeddings, hybrid RAG, provenance, persistent memory, research, retrieval evaluation |
| Tools | Abyssal Lab | Copper Canyon | Capability registries, MCP, A2A, computer use, connector approval, tool routing |
| Reliability | Skyport Armada | Scarlet Temple | Durable replay, sagas, model routing, backpressure, SRE and coding agents |
| Security | Iron Foundry | Moonkeep Castle | Zero trust, runtime EDR, prompt injection, delegated capabilities, tenant isolation, red teaming |
| Applied AI | Volcanic Vault | Crystal Hollow | DeFAI risk, intent verification, cross-chain reconciliation, commerce, creative agents, principal architecture |

### Representative repository lessons

| Project | Engineering principles |
|---|---|
| [NovaCart](https://github.com/suhasagg/NovaCart-AIAssistant) | Typed LangGraph state; source-keyed reducer; dynamic Send fan-out; bounded evaluator feedback; interrupt/resume |
| [CineVerse](https://github.com/suhasagg/CineVerse-Agentic-Entertainment-OS) | Hierarchical domain graphs, parallel production, continuity evaluation and revision-bound approval |
| [Meta Muse Studio](https://github.com/suhasagg/metamuse-studio) | Multi-app orchestration, layered memory, checkpointed actions and human approval |
| [Microsoft Agent Tool Fabric](https://github.com/suhasagg/Microsoft-Agent-Tool-Fabric) | Capability registry, discovery/routing and permission enforcement; retrieved `discovery.py` uses lexical token overlap |
| [Google Context Fabric](https://github.com/suhasagg/google-agent-memory-context-fabric-v2) | Tenant-scoped memory, provenance, purpose, expiration and grants |
| [RAGTrust](https://github.com/suhasagg/ragtrust-zero-trust-provenance-runtime) | Knowledge-supply-chain integrity, authorization, source lineage and context filtering |
| [Enterprise LLM Gateway](https://github.com/suhasagg/Enterprise-LLM-Gateway-AI-Control-Plane) | Model registry, provider routing, quotas, budgets, circuit breakers and evaluation |
| [Durable Workflow Engine](https://github.com/suhasagg/Durable-AI-Workflow-Automation-Engine) | Deterministic replay, activity separation, idempotency, compensation and approval |
| [AgentGuard](https://github.com/suhasagg/AgentGuard-AI-Agent-Runtime-EDR-Autonomous-SOC) | Runtime event correlation, behavioral risk, quarantine and forensic recording |
| [AgentShield](https://github.com/suhasagg/AgentShield-Ethereum-Security-Runtime-for-Autonomous-AI-Agents) | Deterministic policy gates, intent verification, delegated authority, simulation and wallet execution separation |
| [VectorFi](https://github.com/suhasagg/VectorFi) | Structured vault data, vector retrieval, deterministic scoring and grounded recommendations |
| [RestakePilot AI](https://github.com/suhasagg/RestakePilot-AI) | Multi-chain staking/restaking, risk-adjusted decisions and user-controlled execution |

See the game-specific manuals and codex for additional mappings. Repository documentation represents design intent; no claim is made that all described architectures are production-deployed.

## Learning and gameplay features

### Mission-based mastery

Every lesson includes a scenario, principle, architecture path, design trade-off and three multiple-choice questions. Correct and incorrect answers receive explanations. Achieve 3/3 in one attempt to master a mission. Retrying is allowed; first-attempt accuracy is tracked independently so repetition does not erase the original result. Learning XP comes from mastery and architecture challenges, not combat.

### Architecture boss challenges

Assemble components in a valid order for a concrete scenario. For example, a NovaCart-inspired architecture uses the following teaching flow:

```mermaid
flowchart TD
 A[Typed state and orchestrator] --> B[Specialist fan-out]
 B --> C[Reducer and synthesis join]
 C --> D{Evaluator accepts?}
 D -->|Pass| E[Accepted response]
 D -->|Repair within budget| A
 D -->|Budget exhausted| F[Safe fallback]
```

Quality evaluation does not grant external permissions. A real side-effecting action additionally requires an independent deterministic policy check, narrowly scoped approval when required and an idempotent executor. The puzzle verifies a teaching sequence, not the correctness of every possible architecture.

### Engineering laboratories

| Laboratory | What you can explore |
|---|---|
| Scalability | Traffic, cache-hit ratio, workers, capacity and queue behavior |
| RAG economics | Chunk size, retrieval quantity, token consumption and illustrative cost |
| Agent execution | Parallelism, iteration budgets, deadlines and bounded execution |
| Evaluator/policy lab (Repo Quest, Chronicle) | Relevance, completeness, groundedness, failed specialists, retry budget, policy and approval |

The last lab distinguishes RETRY/FALLBACK from HUMAN_REVIEW/BLOCK/ALLOW. It is a deterministic teaching model, not an execution of a real LangGraph graph or a live LLM judge.

### Character and world mechanics

Four selectable, articulated character models are inherited from the original games: Keanu-inspired Shadow, Tom-inspired Vanguard, Dwayne-inspired Titan and Sonic-inspired Velocity. The roster includes distinct speeds/abilities, facial close-up, procedural blinking/mouth movement, walking/running animation, attacks, vitality and energy. Third-person cameras, minimaps, portals, environment geometry, lighting and training enemies create an exploration loop. The human characters use portrait textures on stylized meshes, not photorealistic scans. The fourth character is procedural.

### Controls

| Input | Action |
|---|---|
| WASD / arrow keys | Move |
| Shift | Sprint |
| Space | Jump |
| E | Interact with nearby terminal, relic, shard or portal |
| M | Mission Control / world atlas |
| 1–4 | Switch character |
| C | Character close-up |
| Q / R | Rotate camera |
| F / left click | Attack |
| X | Special ability |
| Esc | Pause / close learning interface |

Basic touch controls are also available in the games. Desktop keyboard/mouse is recommended.

### Progress, interview prep and world unlocking

Complete six missions and the architecture boss in the current realm to enable the next realm in Mission Control. Physical portal travel additionally uses the game-specific knowledge shard/relic objectives. Chronicle's free exploration provides immediate travel. Local browser storage preserves each campaign's progress independently. Interview prompts, self-assessment and exportable reports support reflection; the report is not an externally validated hiring score.

A suggested practice cycle is: study foundations → complete Repo Quest with explanations → revisit the same material in Chronicle without guessing → open the linked repositories and implement an equivalent pattern independently → explain your design under an interview time constraint. See [study guide](docs/STUDY_GUIDE.md).

## Technical architecture

```mermaid
flowchart TD
 L[Root cinematic launcher] --> A[Architect Academy]
 L --> B[Repo Quest]
 L --> C[Chronicle]
 A --> D[Standalone Play.html]
 B --> E[Standalone Play.html]
 C --> F[Standalone Play.html]
 D --> G[Local browser storage]
 E --> G
 F --> G
 B --> H[Repository codex and source map]
 C --> H
```

Each game is a self-contained HTML/CSS/JavaScript application with its own renderer, curriculum, meshes, UI and persistence namespace. The root launcher only links the builds; it does not run all three engines simultaneously or merge saves. WebGL2 is used where available; a CPU canvas polygon renderer provides a stylized fallback. No backend, LLM service, wallet or external API is necessary to play. External repository links require a network connection.

```text
hollywood-adventure-ai-academy/
├── index.html                 # Cinematic game selector
├── README.md                  # This guide
├── ASSET_RIGHTS.md            # Media distribution considerations
├── games/
│   ├── architect-academy/     # Foundations campaign
│   ├── repo-quest/             # Portfolio campaign
│   └── chronicle/              # Exploration campaign
│       # Each includes index.html, Play.html, game.js,
│       # curriculum.js, build.py, assets/ and README.md
├── docs/
│   ├── screenshots/            # Actual rendered screenshots
│   ├── STUDY_GUIDE.md
│   └── VALIDATION.md
├── scripts/
│   ├── build_all.py            # Regenerate all offline builds
│   └── verify.py               # Check packaging and syntax
└── .github/workflows/
    └── validate.yml           # Automated package validation
```

### Development

Edit a game's `curriculum.js` for lessons, `game.js` for mechanics/rendering and `index.html` for the game UI. The games intentionally preserve their original source trees so each can run independently; shared course duplication is intentional in this release. The root launcher and README are newly added. Rebuild after edits:

```bash
python scripts/build_all.py
python scripts/verify.py
```

Node.js is needed only for the optional JavaScript syntax validation, not to play. Python's standard library is sufficient for the build script. Browser tests in the original source trees require Playwright and Chromium (their scripts use `/usr/bin/chromium`; adapt that path for your machine).

## GitHub and GitHub Pages

Suggested repository name: `hollywood-adventure-ai-academy`. Suggested description: **Hollywood-inspired 3D adventure games for mastering System Design, Generative AI and Agentic AI Architecture — three offline campaigns, practical missions, architecture bosses and portfolio-grounded lessons.**

The archive includes user-supplied character artwork with unverified distribution rights. Start with a private repository. Review [ASSET_RIGHTS.md](ASSET_RIGHTS.md) before making it public, sharing screenshots or enabling GitHub Pages. No repository is automatically created or published by this package.

```bash
git init -b main
git add .
git commit -m "Add Hollywood Adventure AI Academy with three learning games"
# Create a private empty repository in your GitHub account first.
git remote add origin https://github.com/YOUR-USERNAME/hollywood-adventure-ai-academy.git
git push -u origin main
```

After clearing rights, for a repository that supports GitHub Pages: open **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/(root)`, and save. Once Pages reports successful deployment, open its displayed URL. The launcher uses relative paths, so it works under a project subdirectory. Pages availability and access depend on repository visibility and account configuration. The included CI workflow validates code; it does not publish anything automatically.

## Testing and limitations

The existing campaigns were tested with a Chromium page harness during their respective creation sessions. This suite adds link, asset, standalone-build and JavaScript syntax checks; see [validation notes](docs/VALIDATION.md). The included screenshots show actual game frames, not photorealistic concept art. Continuous gameplay, all hardware configurations, GPU performance and fresh direct-file launches are not comprehensively verified. Labs, quizzes and architecture checks are curated offline simulations, not live deployments, actual financial operations or automatic evaluations of open-ended system-design answers.

## Attribution and distribution

This is an independent educational game collection. The portfolio links refer to their respective repositories; no affiliation with Hollywood studios, celebrities, Sonic rights holders or companies mentioned in project names is implied. User-supplied artwork and character likenesses require appropriate authorization before public or commercial distribution. See [ASSET_RIGHTS.md](ASSET_RIGHTS.md). No open-source license is assigned to third-party artwork by this package.
