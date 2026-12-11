# Almanac

A city simulation engine in Rust, playable through any frontend.

Almanac is a city simulator whose core runs as a standalone Rust simulation. Games, viewers, tools and agents are all clients of that simulation rather than part of it.

## What makes Almanac different

Separating the simulation from the frontend is not new on its own. Other Rust city sims have done it internally (see [Prior art](#prior-art)). Almanac's difference is treating that separation as **the product**, not an implementation detail.

### 1. The simulation is the deliverable

The simulation ships as:

- a **Rust library** you can embed,
- a **headless server**, and
- a **WebAssembly build** that runs in the browser,

all with a documented, versioned interface. The game is just one client of it.

### 2. Deterministic by default

The same seed plus the same inputs always produce the same city. That makes these cheap:

- replays and "watch this city grow" demos,
- shareable save files,
- regression tests that check simulation behaviour exactly,
- multiplayer by sharing player inputs rather than full world state.

### 3. Multiple real frontends, built in the open

For example, a web viewer, a terminal client and a Bevy or Godot client, all driving the same simulation. Shipping more than one working frontend is what proves the claim, and each one is a dev log entry.

### 4. Built for other uses beyond the game

The same interface lets **AI agents, researchers and modders** drive a city without going through a game UI. There is visible demand for this, for example benchmarks that use city sims to test AI agents.

## Prior art

| Project | How it relates |
|---|---|
| [Citybound](https://github.com/citybound/citybound) | Rust backend with a separate browser UI. Closest architecture, but the split was never the pitch, and the project has been dormant since 2023. |
| [A/B Street](https://github.com/a-b-street/abstreet) | Separate simulation component plus a headless mode with an HTTP API. Focused on real-world traffic planning rather than city building. |
| [Egregoria](https://github.com/Uriopass/Egregoria) | Gridless 3D city builder with the simulation separate from rendering. Closest in spirit, quiet since mid-2025. |
| [CitySim-rs](https://github.com/2222BUG/CitySim-rs) | Bevy city simulation engine focused on deterministic, reproducible simulation. Small and early. |

In all of these, the simulation/frontend boundary serves the project's own UI. None of them treats the simulation as a public, stable surface for other frontends and tools.

## Repository layout

```
site/   Project website and dev log (Zola + Tailwind)
```

### Working on the website

The site's tools (Zola and the Tailwind CLI) are pinned in `site/mise.toml` and installed with [mise](https://mise.jdx.dev):

```sh
cd site
mise trust && mise install
mise run serve   # live preview at http://127.0.0.1:1111
mise run build   # build into site/public/
```

Dev log entries are Markdown files in `site/content/devlog/`. Put a `<!-- more -->` line after the first paragraph to mark the preview shown on the home page.
