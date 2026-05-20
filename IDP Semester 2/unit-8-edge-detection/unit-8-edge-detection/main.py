import imageio
import matplotlib.pyplot as plt
import numpy as np

# Write your function here!


def edge_detect(duck):
    # Define the kernel
    edge_kernel = np.array([[-1, -1, -1],
                            [-1, +8, -1],
                            [-1, -1, -1]])

    # Initializing arrays with padding
    start_image = np.pad(rgb_to_gray(duck), 1)
    final_image = np.zeros_like(duck)

    # Apply the kernel
    for row in range(start_image.shape[0]-2):
        for col in range(start_image.shape[1]-2):
            local_slide = start_image[row:row+3, col:col+3]
            convol_val = np.sum(np.dot(edge_kernel, local_slide))
            if convol_val > 127.5:
                final_image[row, col] = 0
            else:
                final_image[row, col] = 255

    return final_image


def rgb_to_gray(rgb):
    return np.dot(rgb[:, :, :3], [0.2989, 0.5870, 0.1140])


def main():
    duck = imageio.imread("unit-8-edge-detection/duck.jpg")
    duck = edge_detect(duck)
    plt.imshow(duck, cmap='gray')
    plt.savefig("edge_detect.png")


if __name__ == "__main__":
    main()
