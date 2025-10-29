#!/usr/bin/env python3
import random, sys
def gen(n, M, maxh=10):
    h = [str(random.randint(0, maxh)) for _ in range(n)]
    s = str(n) + " " + str(M) + "\n" + " ".join(h) + "\n"
    return s

if __name__ == "__main__":
    print(gen(8, 5))
