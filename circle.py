import numpy as np
import time

chars = np.array(list(" .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"))
h, w = 20, 80
y, x = np.indices((h, w))
cy, cx = (h - 1) / 2, (w - 1) / 2

dx = (x - cx) / 2
dy = y - cy
dist = np.sqrt(dx**2 + dy**2)     # computed once: the distances never change

for frame in range(200):
    radius = 6 + 3 * np.sin(frame * 0.2)  # <- your line

    grid = np.zeros((h, w))
    fade = 0.3 + 0.7 * (1 - (radius - 3) / 6)                 # one number: dims as the circle grows
    brightness = (1 - dist / radius) * fade     # per-cell glow, scaled by fade
    grid[dist < radius] = brightness[dist < radius]
    
    print("\033[H", end="")
    for row in chars[(grid * (len(chars) - 1)).astype(int)]:
        print("".join(row))
    time.sleep(0.05)