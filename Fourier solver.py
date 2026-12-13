#Access data file
import numpy as np
from pathlib import Path
path = Path.home() / "D:" / "Engineering scripting"/ "Fourier transform" /"data.csv"

data = np.loadtxt(path, delimiter=",", skiprows=1)
#Retrieve data
x = data[:, 0].tolist()
y = data[:, 1].tolist()


#Equality approximate function 
def equal(a,b):
    return True if abs(a-b) < 1e-2 else False

#Derivative (approx)
def derivative(x,y,i): 
    try:
        return (y[i+1] - y[i])/(x[i+1] - x[i])
    except:
        return False

#Fundamental frequency approximate function
#To simplify, let reference point be first point
from math import pi,sin,cos

def fundamentals(x_list,y_list):
    T_p, w_p, f_p = False, False, False
    for i in range(1,len(x_list)):
        if equal(y_list[i],y_list[0]) and equal(derivative(x_list,y_list,i),derivative(x_list,y_list,0)):
            T_p = x_list[i]
            w_p, f_p, idx = 2*pi / T_p, 1 / T_p, i
            break
    return T_p, w_p, f_p, idx

#Integrate function (approx)
#To simplify, lower bound is the first point
def integrate(f,x_list,y_list, end_idx):
    sum = 0
    step = x_list[1] - x_list[0]
    for i in range(end_idx + 1):
        sum += f(x_list[i]) * y_list[i] * step
    return sum

#Fourier solve function, return a0, ak, bk for k values from 0 -> 1000 
def solve(x_list,y_list):
    a0,ak,bk = 0, {}, {}   
    (Tp, wp, fp, idx) = fundamentals(x_list,y_list)

    #Solve for a0 (DC Component)
    a0 = 1/Tp * integrate(lambda x: 1,x_list,y_list,idx)

    #Solve for ak from k = 0 -> k = 1000
    for k in range(1001):
        ak[f"a{k}"] = fp * integrate(lambda t: cos(k*wp*t), x_list, y_list,idx)
        bk[f"b{k}"] = fp * integrate(lambda t: sin(k*wp*t), x_list, y_list,idx)

    return Tp, wp, fp, a0, ak, bk

# Main program

print("Solving Fourier parameters from data file up to k = 1000...")
(t,w,f,ans1,ans2,ans3) = solve(x,y)
print(ans2)
print(ans3)
print("Tp = ",t, end = " ")
print("w = ", w, end= " ")
print("f = ", f, end = " ")
print("a0 = ", ans1, end = " ")

import matplotlib.pyplot as plt
plt.plot(x, y)
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("Initial random signal")
plt.show()

#Reconstruct signal from Fourier approximation
re_V_comp = [] #1000 components of Fourier approximation
re_V = []
for k in range(1,1001):
    re_V_comp.append(lambda t,k=k: 2*(ans2[f"a{k}"] * cos(k*w*t) + ans3[f"b{k}"] * sin(k*w*t)))

for t in x:
    v = ans1
    for f in re_V_comp:
        v += f(t)
    re_V.append(v)

plt.plot(x,re_V)
plt.title("Reconstructed signal from parameters")
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.show()


