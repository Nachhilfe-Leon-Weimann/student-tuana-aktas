# Importe

import matplotlib.pyplot as plt
from scipy import integrate

# DGL-Funktion


# v(t) = t**2 -> scipy: v = list(t**2) = [t**2]


def dgl(t, v, k):
    # v[0] für v(t), da scipy eine Liste von Funktionen erwartet. [0] da nur eine Funktion / bzw. erste uns interessiert
    # v[0] = v(t), v[1] = h(t)
    return [
        k * (v[0] ** 2) - 9.81,  # v'(t)
        v[0],  # h'(t)
    ]


# Vorbereitung (z.B. Anfangswerte)


t_span = [0, 20]  # Index 0: Start, Index 1: Ende
k = 9e-4
v0 = [0, 1200]  # Index 0: v(0), Index 1: h(0)


# Simulation


sol = integrate.solve_ivp(dgl, t_span, v0, args=(k,))


# Ausgabe der Ergebnisse

print(sol)

plt.plot(sol["t"], sol["y"][0])
plt.xlabel("Zeit [s]")
plt.ylabel("Geschwindigkeit [m/s]")
plt.savefig("ergebnis.png")
