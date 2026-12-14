'''
Title: random.py
Author: Nathan Sajdak
Date: 01 December 2026
'''

import numpy as np
from matplotlib import pyplot as plt
import random

def randomWalk(n):
    walk = [0]
    for i in range(n-1):
        walk.append(walk[-1] + random.randint(-1,1))
    
    return walk
    

n = 100
walkers = 500


#Question 2
plt.figure()
plt.plot(range(n), randomWalk(n), label='Walk 1')
plt.plot(range(n), randomWalk(n), label='Walk 2')
plt.xlabel('Steps')
plt.ylabel('Distance from start (units)')
plt.title(f'Distance from the start for {n} random steps')
plt.legend(loc="upper left", fontsize=10)
plt.show()


#Question 3
arr = np.zeros((walkers, n), dtype=float)

for i in range(walkers):
    arr[i] = randomWalk(n)

x_n = np.mean(arr, axis=0)
x2_n = np.mean(arr**2, axis=0)


plt.figure()
plt.plot(range(n), x_n)
plt.xlabel('Steps')
plt.ylabel('Mean displacement (units)')
plt.title(f'Mean displacement for {walkers} walkers over {n} random steps')
plt.show()

plt.figure()
plt.plot(range(n), x2_n)
plt.xlabel('Steps')
plt.ylabel('Mean displacement squared (units)')
plt.title(f'Mean displacement squared for {walkers} walkers over {n} random steps')
plt.show()
