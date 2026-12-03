def gen(rng):
    """Random input inside the constraints, small enough to compare with brute force."""
    n = rng.randint(3, 12)
    p = rng.choice([0.0, 0.2, 0.4, 0.7, 1.0])  # share of candles; 0 and 1 give no-candle and all-candle strings
    s = "".join("|" if rng.random() < p else "*" for _ in range(n))
    queries = []
    for _ in range(rng.randint(1, 6)):
        a, b = rng.randrange(n), rng.randrange(n)
        queries.append([min(a, b), max(a, b)])
    return {"s": s, "queries": queries}
