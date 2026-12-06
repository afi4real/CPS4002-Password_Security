#creating graphs using matplotlib

import matplotlib.pyplot as plt
import os


def create_graphs(lengths, spaces, average, worst):

    os.makedirs("graphs", exist_ok=True) #if already exist, will not generate

    #graph 1: password space
    plt.plot(lengths, spaces, marker="o")
    plt.yscale("log")
    plt.title("Password Length against Password Space Size")
    plt.xlabel("Password length (characters)")
    plt.ylabel("Number of valid passwords")
    plt.grid(True)
    plt.savefig("graphs/graph_space_size.png", dpi=300)
    plt.close()

    #graph 2: guessing time
    avg_years = [x / 31536000 for x in average]
    worst_years = [x / 31536000 for x in worst]

    plt.plot(lengths, avg_years, marker="o", label="Average case")
    plt.plot(lengths, worst_years, marker="s", label="Worst case")
    plt.yscale("log")
    plt.title("Password Length against Guessing Time")
    plt.xlabel("Password length (characters)")
    plt.ylabel("Time to guess (years)")
    plt.legend()
    plt.grid(True)
    plt.savefig("graphs/graph_guessing_time.png", dpi=300)
    plt.close()

    #graph 3: probabilities
    probabilities = [1 / x for x in spaces]

    plt.plot(lengths, probabilities, marker="o")
    plt.yscale("log")
    plt.title("Password Length against Probability of a Correct Guess")
    plt.xlabel("Password length (characters)")
    plt.ylabel("Probability of one correct guess")
    plt.grid(True)
    plt.savefig("graphs/graph_probability.png", dpi=300)
    plt.close()

    print("Three graphs saved in the graphs folder.")
