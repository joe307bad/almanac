+++
title = "Roads That Grow"
date = 2026-10-05
description = "A road network that spreads outward from the town centre."

[extra]
author = "Joe"
gif = "/devlog/roads.gif"
+++
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

<!-- more -->

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Growth is a frontier walk over the grid. Each step pops a random node and tries two directions:

```rust
use rand::{seq::SliceRandom, Rng};
use std::collections::HashSet;

type Node = (i32, i32);

pub fn grow_roads(rng: &mut impl Rng, start: Node, max_segments: usize) -> Vec<(Node, Node)> {
    let mut segments = Vec::new();
    let mut frontier = vec![start];
    let mut seen = HashSet::from([start]);

    while let Some(i) = (!frontier.is_empty()).then(|| rng.gen_range(0..frontier.len())) {
        let (x, y) = frontier.swap_remove(i);
        let mut dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)];
        dirs.shuffle(rng);
        for (dx, dy) in &dirs[..2] {
            let next = (x + dx, y + dy);
            if seen.insert(next) {
                segments.push(((x, y), next));
                frontier.push(next);
            }
        }
        if segments.len() >= max_segments { break; }
    }
    segments
}
```

Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit.
