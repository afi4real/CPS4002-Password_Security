# CPS4002 - Password Security

from calculations import (
    valid_passwords,
    total_passwords,
    probability,
    avg_time,
    worst_time,
    years,
    verify
)

from visualizations import create_graphs


def main():

    lengths = [6, 7, 8, 9, 10, 11, 12]

    spaces = []
    average = []
    worst = []

    print("PASSWORD SECURITY PROJECT")
    print("-" * 50)

#predictions before calculations
    print("PREDICTION")
    print("-" * 50)

    print("I predict that longer passwords will have a much larger password space.")
    print("Each extra character should increase the password space by approximately 72 times.")

#results for each password length
    for n in lengths:

        space = valid_passwords(n)

        spaces.append(space)
        average.append(avg_time(space))
        worst.append(worst_time(space))

        print("Password length:", n)
        print("Password space:", space)
        print("One guess probability:", probability(1, space))
        print("Average time:", years(avg_time(space)), "years")
        print("Worst case time:", years(worst_time(space)), "years")

    #original eight character password policy
    print("EIGHT CHARACTER PASSWORD POLICY")
    print("-" * 50)

    all_passwords = total_passwords(8)
    valid = valid_passwords(8)

    print("All possible passwords:", all_passwords)
    print("Valid passwords:", valid)
    print("Invalid passwords:", all_passwords - valid)

    #probability after different attempts
    print("PROBABILITY AFTER DIFFERENT ATTEMPTS")
    print("-" * 50)

    for attempts in [1000, 1000000, 1000000000]:
        print(attempts, "attempts:", probability(attempts, valid))

    #five wrong attempt lockout
    print("FIVE ATTEMPT ACCOUNT LOCKOUT")
    print("-" * 50)

    for n in lengths:

        space = valid_passwords(n)

        print(
            "Length", n,
            "| Probability:",
            probability(5, space)
        )

    #prediction and growth ratio
    print("PASSWORD SPACE GROWTH")
    print("-" * 50)

    for i in range(1, len(lengths)):

        ratio = spaces[i] / spaces[i - 1]

        print(
            lengths[i - 1], "to", lengths[i],
            "| Growth ratio:", round(ratio, 2)
        )

    #verify formula
    print("FORMULA VERIFICATION")
    print("-" * 50)

    for n in [4, 5, 6]:
        if verify(n):
            print("Length", n, ": Pass")
        else:
            print("Length", n, ": Fail")

    print("Calculation check: 72^8 =", total_passwords(8))

    #generating graphs
    create_graphs(lengths, spaces, average, worst)

    print("Project completed successfully.")


if __name__ == "__main__":
    main()
