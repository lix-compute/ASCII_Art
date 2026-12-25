import numpy as np
import time, os

chars = np.array(list(" |dneiowmslpa<>??()&@#!$^nnrfoNDFSBFIBEMin<>S*#%#&*@().'`^,:;Il!i><~+_-?][}{1)(|*#MW&8%B@#_"))
h , w = 20, 80
y, x = np.indices((h, w))

#grid = x / (w-1) basis of left to right gradient 


cy , cx = (h - 1) / 2, (w - 1) / 2
dy = y - cy
dx = (x - cx)

y_axis = 0.05
origin = 0.45
x_axis = 0.5

dist = np.sqrt(dx**2 + dy**2)  

wave = cy - 6 * np.sin((x - cx) * 0.15)
on_wave = np.abs(y - wave) < 0.5    

for frame in range(400):
    grid = np.zeros((h, w))
    grid[:, 40] = 0.02                    # y axis
    grid[10, :] = 1                    # x axis

    pos = frame % w                       # spot's column: 0, 1, 2 ... 79, then back to 0
    glow = np.clip(1 - np.abs(x - pos) / (len(chars) - 1), 0, 1)
    grid[on_wave] = glow[on_wave]  

    print("\033[H", end="")
    for row in chars[(grid * (len(chars) - 1)).astype(int)]:
        print("".join(row))
    time.sleep(0.05)
     



