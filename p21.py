import math
import os

# Returns the square root of n.
# Note that the function
def squareRoot(n,epsilon=0.00001):

    # We are using n itself as
    # initial approximation This
    # can definitely be improved
    x = n
    y = 1

    # e decides the accuracy level
    # e = 0.0000001
    while x - y > epsilon:

        x = (x + y) / 2
        y = n / x

    return x

os.system("cls" if os.name == "nt" else "clear")

# Driver program to test
# above function
n = 50
epsilon = 0.00000000000001
print(
    "Square root of",
    n,
    "is",
    round(squareRoot(n,epsilon), 8),
    "compared to",
    round(math.sqrt(n), 8),end="\n\n",
)

# This code is contributed by
# Smitha Dinesh Semwal
