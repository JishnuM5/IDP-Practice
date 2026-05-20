import imageio
import matplotlib.pyplot as plt

# Write your function here!


def duckie_hat(duck):
    hatted_duck = duck.copy()

    hatted_duck[20:75, 85:135] = [0, 255, 0]
    hatted_duck[75:90, 60:160] = [0, 255, 0]

    return hatted_duck


def main():
    duck = imageio.imread("duck.jpg")
    duck = duckie_hat(duck)
    plt.imshow(duck)
    plt.savefig("duckie_hat.png")


if __name__ == "__main__":
    main()
