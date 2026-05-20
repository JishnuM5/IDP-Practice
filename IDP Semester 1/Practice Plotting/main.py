import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set()


def main():
    # Read iris.csv file using pandas library
    df = pd.read_csv('Practice Plotting/iris_missing.csv')
    df = df.fillna(0)

    # TODO: Plot petal_width vs petal_length
    sns.regplot(data=df, x='petal_length', y='sepal_length', color='g')

    # TODO: Change the axis labels and title of the graph
    plt.title('Petal Length vs Sepal Length')
    plt.xlabel('Petal Length (cm)')
    plt.ylabel('Sepal Length (cm)')

    # Save the plot to a file
    # For this problem, we need an extra parameter for a better layout.
    plt.savefig('plot.png', bbox_inches='tight')


if __name__ == '__main__':
    main()
