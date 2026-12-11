+++
title = "Generating the Land"
date = 2026-09-14
description = "Heightmaps, coastlines and the first patch of grass."

[extra]
author = "Joe"
gif = "/devlog/terrain.gif"
+++
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

<!-- more -->

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Each tile's height comes from a few octaves of noise, then gets bucketed into a `Terrain` kind:

```rust
use noise::{Fbm, NoiseFn, Perlin};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Terrain { Water, Sand, Grass, Rock }

pub fn generate(width: usize, height: usize, seed: u32) -> Vec<Terrain> {
    let fbm = Fbm::<Perlin>::new(seed);
    (0..width * height)
        .map(|i| {
            let (x, y) = ((i % width) as f64, (i / width) as f64);
            match fbm.get([x / 64.0, y / 64.0]) {
                h if h < -0.25 => Terrain::Water,
                h if h < -0.10 => Terrain::Sand,
                h if h > 0.55 => Terrain::Rock,
                _ => Terrain::Grass,
            }
        })
        .collect()
}
```

Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit.
