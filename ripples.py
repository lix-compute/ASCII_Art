import numpy as np
import time, os

chars = np.array(list(" .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"))
h, w = 20, 80
y, x = np.indices((h, w))
cy, cx = (h - 1) / 2, (w - 1) / 2

dx = (x - cx) / 2
dy = y - cy
dist = np.sqrt(dx**2 + dy**2)

os.system("")                                   # turn on escape codes on Windows
for frame in range(300):
    grid = (np.sin((dist*1) - frame * 0.5) + 1) / 2

    print("\033[H", end="")                     # redraw from the top-left
    for row in chars[(grid * (len(chars) - 1)).astype(int)]:
        print("".join(row))
    time.sleep(0.05)