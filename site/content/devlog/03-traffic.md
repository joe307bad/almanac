+++
title = "First Traffic"
date = 2026-11-02
description = "Cars arrive, pick lanes and loop around the city blocks."

[extra]
author = "Joe"
gif = "/devlog/traffic.gif"
+++
Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.

<!-- more -->

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.

Cars are plain data, advanced in a fixed-timestep system:

```rust
#[derive(Debug)]
pub struct Car {
    pub lane: LaneId,
    pub progress: f32, // 0.0..1.0 along the lane
    pub speed: f32,    // lanes per second
}

pub fn step_traffic(cars: &mut [Car], lanes: &Lanes, dt: f32) {
    for car in cars.iter_mut() {
        car.progress += car.speed * dt;
        if car.progress >= 1.0 {
            car.progress -= 1.0;
            car.lane = lanes.next(car.lane);
        }
    }
}
```

Lane lengths live in `config/traffic.toml`:

```toml
[lanes]
default_speed = 0.35
max_cars_per_lane = 6
```

Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit.
