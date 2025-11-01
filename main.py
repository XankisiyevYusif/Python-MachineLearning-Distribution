import numpy as np
import matplotlib.pyplot as plt

normal_data = np.random.normal(loc=50, scale=10, size=1000)

uniform_data = np.random.uniform(low=0, high=100, size=1000)

poisson_data = np.random.poisson(lam=5, size=1000)

plt.figure(figsize=(15, 4))

plt.subplot(1, 3, 1)
plt.hist(normal_data, bins=30, color='skyblue', edgecolor='black')
plt.title("Normal Paylanma (Gaussian)")
plt.xlabel("Deyerler")
plt.ylabel("Tezlik")

plt.subplot(1, 3, 2)
plt.hist(uniform_data, bins=30, color='lightgreen', edgecolor='black')
plt.title("Uniform Paylanma")
plt.xlabel("Deyerler")
plt.ylabel("Tezlik")

plt.subplot(1, 3, 3)
plt.hist(poisson_data, bins=30, color='salmon', edgecolor='black')
plt.title("Poisson Paylanması")
plt.xlabel("Deyerler")
plt.ylabel("Tezlik")

plt.tight_layout()
plt.show()
