import matplotlib.pyplot as plt
from random import random,randint
from pathlib import Path

#Assign path of csv file
path = Path.home() / "D:" / "Engineering scripting"/ "Fourier transform" /"data.csv"


#Random sign function
sign = lambda x: -1 if x < 0.5 else 1

#Time step between two data points
step = 1e-3

# Generate a random piece of signal first
def rand_sig_piece():
    y = [random() * randint(10,30)]
    y_size = 3 * randint(1000,3000)
    while len(y) < y_size:
        y.append(y[-1] + 100 * sign(random()) * random() * step)
    return y


# Generate a periodic signal from the previously generated piece of signal
def periodic_sig():
    return 3 * rand_sig_piece()

sig_y = periodic_sig()
sig_x = [step * i for i in range(len(sig_y))]

#Write data into csv file

import csv

with open(path, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["x", "y"])

    for a, b in zip(sig_x, sig_y):
        writer.writerow([a, b])


plt.plot(sig_x, sig_y)
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("Random signal generator")
plt.show()