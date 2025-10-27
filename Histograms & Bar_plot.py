import matplotlib.pyplot as plt


def make_hist(data):
    plt.hist(data, bins = 6)
    plt.title ("height")
    plt.show()

data = [2, 4, 6, 4, 4, 5, 6, 3, 4, 5,4, 6,4, 5, 7, 8]
make_hist(data)
