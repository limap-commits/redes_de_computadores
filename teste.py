import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

num = 1000
probabilidade = 0.3

# gera tudo de uma vez
resultados = np.random.rand(num) < probabilidade
medias = np.cumsum(resultados) / np.arange(1, num+1)

fig, ax = plt.subplots()
line, = ax.plot([], [], '-k')

ax.set_xscale("log")
ax.set_xlim(1, num)
ax.set_ylim(0, 1)
ax.axhline(y=probabilidade, linestyle='--', color='red')

def update(frame):
    line.set_data(np.arange(1, frame+1), medias[:frame])
    return line,

ani = FuncAnimation(
    fig,
    update,
    frames=num,
    blit=False
)

ani.save("simulacao.gif", writer=PillowWriter(fps=30))
plt.close()