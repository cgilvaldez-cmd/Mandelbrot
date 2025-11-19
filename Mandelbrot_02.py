# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 23:00:35 2025

@author: Carlos Gil
"""

import numpy as np
import matplotlib.pyplot as plt


width, height = 800, 800

xmin, xmax = -2.0, 1.0
ymin, ymax = -1.5, 1.5


mat = np.zeros((height, width))

max_iter = 100


for ix in range(width):
    for iy in range(height):
        
   
        x = xmin + (xmax - xmin) * ix / (width - 1)
        y = ymin + (ymax - ymin) * iy / (height - 1)
        c = complex(x, y)
        
        z = 0
        iter_count = 0
        
      
        while abs(z) <= 2 and iter_count < max_iter:
            z = z*z + c
            iter_count += 1
        mat[iy, ix] = iter_count


plt.imshow(mat, extent=[xmin, xmax, ymin, ymax])
plt.show()

plt.close()
plt.show()