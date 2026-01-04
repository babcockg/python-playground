import math

def leibniz():
    # pi = 4 * sum_{n=0..inf} (-1)^n / (2n+1)
    pi = 0.0
    sign = 1.0
    n = 0
    while True:
        pi += sign * 4.0 / (2 * n + 1)
        yield n + 1, pi
        sign = -sign
        n += 1

def nilakantha():
    # pi = 3 + 4/(2*3*4) - 4/(4*5*6) + 4/(6*7*8) - ...
    pi = 3.0
    n = 2
    k = 0
    sign = 1.0
    while True:
        term = 4.0 / (n * (n + 1) * (n + 2))
        pi += sign * term
        yield k + 1, pi
        sign = -sign
        n += 2
        k += 1

def gauss_legendre():
    # Quadratic convergence
    a, b = 1.0, 1.0 / math.sqrt(2.0)
    t, p = 0.25, 1.0
    i = 0
    while True:
        i += 1
        an = (a + b) / 2.0
        bn = math.sqrt(a * b)
        tn = t - p * (a - an) ** 2
        pn = 2.0 * p
        a, b, t, p = an, bn, tn, pn
        pi = (a + b) ** 2 / (4.0 * t)
        yield i, pi

def run(method="gauss-legendre", tol=1e-12, max_iter=25):
    if method == "leibniz":
        gen = leibniz()
    elif method == "nilakantha":
        gen = nilakantha()
    elif method == "gauss-legendre":
        gen = gauss_legendre()
    else:
        raise ValueError("Unknown method")

    prev = None
    for i, estimate in gen:
        print(f"{i}\t{estimate}")
        if prev is not None and abs(estimate - prev) < tol:
            break
        if i >= max_iter:
            break
        prev = estimate

if __name__ == "__main__":
    # Choose: "leibniz", "nilakantha", or "gauss-legendre"
    run(method="gauss-legendre", tol=1e-15, max_iter=1000)