import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
def solve_system(A, B):
    det = np.linalg.det(A)
    if det == 0:
        print("The determinant is 0, the system may have no solution or many solutions.")
        rank_A = np.linalg.matrix_rank(A)
        rank_AB = np.linalg.matrix_rank(np.hstack([A, B.reshape(-1,1)]))
        if rank_A == rank_AB:
            print("Infinite solutions (the planes are coincident).")
        else:
            print("No solution (the planes are parallel and distinct).")
        return None
    else:
        X = np.linalg.solve(A, B)
        print(f"The unique solution is: x = {X[0]}, y = {X[1]}, z = {X[2]}")
        return X

A1 = np.array([[1, 1, -1], [2, -1, 1], [3, 2, 1]])
B1 = np.array([3, 3, 9])

A2 = np.array([[1, 1, -1], [2, 2, -2], [3, 3, -3]])  
B2 = np.array([3, 6, 9])  

A3 = np.array([[1, 2, -1], [2, 4, -2], [3, 6, -3]]) 
B3 = np.array([3, 6, 9]) 

print("Solving for Case 1: Unique Solution")
X1 = solve_system(A1, B1)

print("\nSolving for Case 2: No Solution")
X2 = solve_system(A2, B2)

print("\nSolving for Case 3: Infinite Solutions")
X3 = solve_system(A3, B3)


if X1 is not None:
    x_vals = np.linspace(-10, 10, 10)
    y_vals = np.linspace(-10, 10, 10)
    X_grid, Y_grid = np.meshgrid(x_vals, y_vals)

    Z1 = X_grid + Y_grid - 3

    Z2 = 3 - 2*X_grid + Y_grid

    Z3 = 9 - 3*X_grid - 2*Y_grid

    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(X_grid, Y_grid, Z1, alpha=0.5, rstride=100, cstride=100, color='blue', label="Plane 1")
    ax.plot_surface(X_grid, Y_grid, Z2, alpha=0.5, rstride=100, cstride=100, color='green', label="Plane 2")
    ax.plot_surface(X_grid, Y_grid, Z3, alpha=0.5, rstride=100, cstride=100, color='red', label="Plane 3")

    ax.scatter(X1[0], X1[1], X1[2], color='black', s=100, label=f"Intersection: ({X1[0]:.2f}, {X1[1]:.2f}, {X1[2]:.2f})")

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Intersection of Three Planes (Unique Solution)')
    ax.legend()

    plt.show()
