#mathematical calculations for password security

LOWER = 26
UPPER = 26
DIGITS = 10
SYMBOLS = 10

SPEED = 1000000

#calculating all possible passwords
def total_passwords(n):
    return 72 ** n


#calculating passwords containing all four character types
def valid_passwords(n, lower=26, upper=26, digits=10, symbols=10):

    total = lower + upper + digits + symbols

    #password missing one type
    one = (
        (total - lower) ** n +
        (total - upper) ** n +
        (total - digits) ** n +
        (total - symbols) ** n
    )

    #password missing two types
    two = (
        (lower + upper) ** n +
        (lower + digits) ** n +
        (lower + symbols) ** n +
        (upper + digits) ** n +
        (upper + symbols) ** n +
        (digits + symbols) ** n
    )

   #password missing three types
    three = (
        lower ** n + upper ** n +
        digits ** n + symbols ** n
    )

    return total ** n - one + two - three


#correctly guessing probability
def probability(attempts, space):
    return min(attempts, space) / space


#guessing times
def avg_time(space):
    return (space + 1) / (2 * SPEED)


def worst_time(space):
    return space / SPEED


#converting seconds into years
def years(seconds):
    return seconds / 31536000


#checking the formula using a small cases
def verify(n):

    formula = valid_passwords(n, 2, 2, 2, 2)
    count = 0

    for password in range(8 ** n):

        p = []
        number = password

        for i in range(n):
            p.append(number % 8)
            number //= 8

        lower = any(x < 2 for x in p)
        upper = any(2 <= x < 4 for x in p)
        digits = any(4 <= x < 6 for x in p)
        symbols = any(x >= 6 for x in p)

        if lower and upper and digits and symbols:
            count += 1

    return formula == count
