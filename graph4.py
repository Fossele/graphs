import numpy as np
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation

def f(x, y):
    k = -(x**2 + y**2)
    return (x**2) + (3*(y**2))*(np.exp(k))

x = np.linspace(-6, 6, 30)
y = np.linspace(-6, 6, 30)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

tri = Triangulation(X.ravel(), Y.ravel())

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot_trisurf(tri, Z.ravel(), cmap='cool', edgecolor='none', alpha=0.8)

ax.set_title('Surface Triangulation Plot')
ax.set_xlabel('x', fontsize = 16)
ax.set_ylabel('y', fontsize = 16)
ax.set_zlabel('z', fontsize = 16)

plt.show()