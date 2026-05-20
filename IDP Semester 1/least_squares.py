import numpy as np
import matplotlib.pyplot as plt


def lists_to_matrices(input, output, n):
    """
    This method converts a set of inputs and outputs to A matrix X and vector Y
    It returns X, the transpose of X, and Y
    """
    Y = np.transpose([np.array(output)])
    # The first row of X is all ones (each element to the 0th power)
    X_list = [[1]*len(input)]

    # Each next row of X is added, taken to their corresponding powers
    for i in range(1, n + 1):
        row = [num ** i for num in input]
        X_list.append(row)

    X_T = np.array(X_list)
    X = np.transpose(X_T)
    return (X, X_T, Y)


def least_squares(input, output, n):
    """
    This method calculates the least-squares solution "normally"
    It returns a matrix with coefficients for the polynomial
    It takes the inputs, outputs, and the polynomial order
    """
    X, X_T, Y = lists_to_matrices(input, output, n)
    # Using Theorem 26.2 to calculate the coefficient matrix
    B = np.linalg.inv(X_T @ X) @ X_T @ Y
    return B.tolist()


def qr_least_squares(input, output, n):
    """
    This method calculates the least-squares solution using QR decomposition
    It returns a matrix with coefficients for the polynomial
    It takes the inputs, outputs, and the polynomial order
    """
    X, X_T, Y = lists_to_matrices(input, output, n)
    # X_T = np.array([[1, 1, 0], [1, 0, 1]])
    # The first vector of X (normalized) is set as the first of Q
    Q_T = np.array([X_T[0] / np.linalg.norm(X_T[0])])
    # 'i' is the number of the current vector: v1, v2, etc.
    for i in range(1, n+1):
        v = X_T[i]
        # This loop iterates through all vectors before the current one
        # It subtracts their projections from the current vector
        for j in range(i-1, -1, -1):
            coef = np.dot(X_T[n], Q_T[j]) / np.dot(Q_T[j], Q_T[j])
            v = v - coef * Q_T[j]
        # Normalizing and adding the vector to the matrix
        v = v / np.linalg.norm(v)
        Q_T = np.vstack([Q_T, v])

    # Using QR decomposition to finally find R and the coefficient matrix
    R = Q_T @ X
    B = np.linalg.inv(R) @ Q_T @ Y
    return B.tolist()


def least_squares_plot(input, output, n):
    """
    This method plots the best-fit line for given data on a grid
    It takes the inputs, outputs, and the polynomial order
    """
    # Obtaining the polynomial model's coefficients and plotting original data
    coefs = least_squares(input, output, n)
    coefs.reverse()
    plt.plot(input, output, 'o')

    # Creating a set of 50 x-values, within the range of the input
    poly_x = np.linspace(input[0], input[-1])
    # Finding the polynomial model output for the above x-values
    poly_y = np.polyval(coefs, poly_x)
    plt.plot(poly_x, poly_y)
    plt.show()


def main():
    """
    My main method
    """
    age = [1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5]
    length = [56.6, 59.6, 62.1, 64.2, 66.1, 67.9, 69.5, 70.9]
    least_squares_plot(age, length, 1)
    least_squares_plot(age, length, 2)

    year = [1950, 1965, 1980, 1995, 2010]
    age_exp = [68.14, 70.21, 73.70, 75.98, 78.49]
    coefs = least_squares(year, age_exp, 1)
    qr_coefs = qr_least_squares(year, age_exp, 1)
    print('Coefficient matrix, with Theorem 26.3:    ', coefs)
    print('Coefficient matrix, with QR decomposition:', qr_coefs)


def qr_starter_code():
    """
    This method just shows how I initially approached QR decomposition
    It is unused in my program, and is hard-coded for a sample 3x3 matrix
    """
    X_T = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    print(X_T)
    v0 = X_T[0]
    v0 = v0 / np.linalg.norm(v0)

    v1 = X_T[1] - (np.dot(X_T[1], v0) / np.dot(v0, v0)) * v0
    v1 = v1 / np.linalg.norm(v1)

    v2 = X_T[2] - (np.dot(X_T[2], v1) / np.dot(v1, v1)) * v1 - \
        (np.dot(X_T[2], v0) / np.dot(v0, v0)) * v0
    v2 = v2 / np.linalg.norm(v2)

    Q = np.transpose(np.array([v0, v1, v2]))
    print(Q)


if __name__ == "__main__":
    main()
