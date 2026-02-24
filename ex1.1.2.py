import numpy as np
import matplotlib.pyplot as plt


A = np.array([[2, 3],
              [-4, 1]])

B = np.array([6, -8])


X = np.linalg.solve(A, B)


print(f"The solution is: x = {X[0]}, y = {X[1]}")


x_vals = np.linspace(-10, 10, 400)

y_vals_1 = (6 - 2 * x_vals) / 3  
y_vals_2 = (-8 + 4 * x_vals)    

plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals_1, label="2x + 3y = 6")
plt.plot(x_vals, y_vals_2, label="-4x + y = -8")

plt.scatter(X[0], X[1], color='red', zorder=5, label=f"Solution: ({X[0]:.2f}, {X[1]:.2f})")

plt.axhline(0, color='black',linewidth=1)
plt.axvline(0, color='black',linewidth=1)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Solution of the System of Equations")
plt.legend()
plt.grid(True)
plt.show()
