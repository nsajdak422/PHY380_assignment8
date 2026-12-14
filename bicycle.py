'''
Title: bicycle.py
Author: Nathan Sajdak
Date: 01 December 2026
'''

import numpy as np
from matplotlib import pyplot as plt

#Static variables
v_0 = 4     #m/s
m = 70      #kg
P = 400     #W
t_0 = 0     #s
t_max = 200 #s
dt = 0.1    #s

#Iterable variable declarations
n_steps = int(t_max / dt)
t = np.linspace(t_0, t_max, n_steps + 1)
v = np.zeros(n_steps + 1)
v[0] = v_0


################ Assignemnt 7, Question 3 #####################################
#Euler's Method
for i in range(n_steps):
    v[i+1] = v[i] + dt * P / (m * v[i])
    
#plot 
plt.figure()
plt.plot(t, v)
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.title('Time vs. Velocity of a Bicyclist; Based on Eulers Method')
plt.show()


############## Assignment 8, Question 1A ######################################
#Static Variables
C_D = 0.9  #constant
A = 0.33   #m^2
p = 1.225  #kg/m^3

for i in range(n_steps):
    v[i+1] = v[i] + dt * (P / (m * v[i]) - 0.5 * C_D * p * A * v[i]**2 / m)
    
#plot 
plt.figure()
plt.plot(t, v)
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.title('Time vs. Velocity of a Bicyclist; F_drag included')
plt.show()


############## Assignment 8, Question 1B ######################################
#Static Variables
n = 2e-5  #Pa*s
h = 2     #m

for i in range(n_steps):
    a_P = P / (m * v[i])
    a_drag = 0.5 * C_D * p * A * v[i]**2 / m
    a_drag_visc = n * A * v[i] / h / m
    v[i+1] = v[i] + dt * (a_P - a_drag - a_drag_visc)
    
#plot 
plt.figure()
plt.plot(t, v)
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.title('Time vs. Velocity of a Bicyclist; F_drag and F_drag_viscous included')
plt.show()


############## Assignment 8, Question 1EC #####################################
#Static Variables
grade = 10  #percentage
g = 9.81    #m/s^2

theta = np.arctan(grade / 100) #grade angle in radians

for i in range(n_steps):
    a_P = P / (m * v[i])
    a_drag = 0.5 * C_D * p * A * v[i]**2 / m
    a_drag_visc = n * A * v[i] / h / m
    a_grade = g * np.sin(theta)
    v[i+1] = v[i] + dt * (a_P - a_drag - a_drag_visc - a_grade)
    
#plot 
plt.figure()
plt.plot(t, v)
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.title(f'Time vs. Velocity of a Bicyclist; Air resistance and a {grade}% grade')
plt.show()

