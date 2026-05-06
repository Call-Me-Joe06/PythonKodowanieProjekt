import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

x = np.arange(1,51, 1)
y = np.random.randint(-15, 35, size=50)

# =======================================================================================================
# matplotlib - wykres liniowy z trzema seriami danych (°C, °F, K) oraz linią odniesienia dla 0°C (32°F) =
# =======================================================================================================

plt.plot(x,y, color='purple', marker='o', linestyle='-', label='Temperatura (°C)')
plt.plot(x, y*1.8+32, color='red', marker='s', linestyle='-', label='Temperatura (°F)')
plt.plot(x, y+273.15, color='blue', marker='^', linestyle='-', label='Temperatura (K)')
plt.axhline(0, color='cyan', linestyle='--', label='0°C (32°F)')
plt.xlabel('Dzień')
plt.ylabel('Temperatura')
plt.title('Temperatura na przestrzeni 50 dni')
plt.legend()
plt.show()

# =================================================================================================================
# matplotlib - wykres liniowy z trzema seriami danych (°C, °F, K) oraz linią odniesienia dla 0°C (32°F) - funkcja =
# =================================================================================================================

fig, ax = plt.subplots()
ax.plot(x,y, color='purple', marker='o', linestyle='-', label='Temperatura (°C)')
ax.plot(x, y*1.8+32, color='red', marker='s', linestyle='-', label='Temperatura (°F)')
ax.plot(x, y+273.15, color='blue', marker='^', linestyle='-', label='Temperatura (K)')
ax.axhline(0, color='cyan', linestyle='--', label='0°C (32°F)')
ax.set_xlabel('Dzień')
ax.set_ylabel('Temperatura')
ax.set_title('Temperatura na przestrzeni 50 dni')
ax.legend()
plt.show()