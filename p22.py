# https://www.youtube.com/shorts/dGVJ-d4E1b0

import math
def calc_square(k):
    i1 = int(str(k)[0])
    i2 = int(str(k)[1])
    i3 = i1 * i2 * 2
    # print(f"{i1**2} {i3} {i2**2}")
    i1 = i1 ** 2
    i2 = i2 ** 2
    return (i1*100 + i3*10 + i2)

for k in range(10,101):
    print(f"{k} : {k**2} {calc_square(k)}")