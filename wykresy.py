import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from tkinter import Tk
from tkinter import filedialog

file = "P10_profil_terenowy_B_100pkt.txt" 
data = np.genfromtxt(file, delimiter=';', skip_header=1)
nr_p = data [:, 0]
x = data [:, 1]
y = data [:, 2]
y = y.reshape(-1, 1) #wektor kolumnowy
a = []
for i in x:
    a.append([1, i, i**2, i**3])
A = np.array(a)
a = np.linalg.inv(A.T@A)@A.T @ y
y_hat = A @ a

plt.scatter(x, y, color='blue', label='Dane')
plt.plot(x, y_hat, color='red', label='Regresja liniowa')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Regresja liniowa')
plt.legend()
plt.show()
