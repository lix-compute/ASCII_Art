import numpy as np
import time, os 

chars = np.array(list(" |qwertyuiopasdfghjklzxcvbnm,./;'[]1234567890!@#$%^&*()__+:?><ZXCVBNMASDFGHJKLQWERTYUIOP_"))
h, w = 20, 80
y, x = np.indices((h,w))

cy , cx = (h-1)/2, (w-1)/2
dx = (x - cx)
dy = y - cy
dist = np.sqrt(dx**2 + dy**2)  

wave = cy - 6 * np.cos((x-cx)*0.15)
on_wave = np.abs(y-wave) < 0.5


os.system("")
for frame in range(300):
    grid = np.zeros((h,w))
    grid[:, 40] = 0.02
    grid[10, :] = 1
    pos = frame % w
    glow = np.clip(1 - np.abs(x - pos) / (len(chars) - 1), 0,1)
    grid[on_wave] = glow[on_wave]

    print("\033[H", end="")
    for row in chars[(grid * (len(chars) - 1)).astype(int)]:
        print("".join(row))
    time.sleep(0.05)