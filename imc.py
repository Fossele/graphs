import numpy as np
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation

def f(x, y):
   
    return x/(y**2)

x = np.linspace(1, 10, 30)
y = np.linspace(1, 10, 30)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

tri = Triangulation(X.ravel(), Y.ravel())

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot_trisurf(tri, Z.ravel(), cmap='cool', edgecolor='none', alpha=0.8)

ax.set_title('Surface Triangulation Plot')
ax.set_xlabel('poid', fontsize = 16)
ax.set_ylabel('taille', fontsize = 16)
ax.set_zlabel('IMC', fontsize = 16)

plt.show()