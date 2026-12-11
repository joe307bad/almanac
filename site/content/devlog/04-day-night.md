+++
title = "Day and Night"
date = 2026-12-01
description = "A sun that moves across the sky and windows that light up after dark."

[extra]
author = "Joe"
gif = "/devlog/day-night.gif"
+++
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

<!-- more -->

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

The sky colour is a lerp between night and noon, driven by the clock:

```rust
use std::f32::consts::TAU;

const NIGHT: [f32; 3] = [0.08, 0.09, 0.19];
const NOON: [f32; 3] = [0.67, 0.78, 0.88];

/// `t` is the time of day in `0.0..1.0`, where `0.0` is noon.
pub fn sky_colour(t: f32) -> [f32; 3] {
    let light = 0.5 + 0.5 * (TAU * t).cos();
    std::array::from_fn(|i| NIGHT[i] + (NOON[i] - NIGHT[i]) * light)
}

pub fn window_lit(threshold: f32, light: f32) -> bool {
    threshold > light + 0.1
}
```

Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit.
