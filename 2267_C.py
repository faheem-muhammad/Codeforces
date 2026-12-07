import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos])
        x = int(data[pos + 1])
        pos += 2
        a = data[pos:pos + n]
        pos += n
        a = list(map(int, a))
        primes = []
        y = x
        d = 2
        while d * d <= y:
            if y % d == 0:
                primes.append(d)
                while y % d == 0:
                    y //= d
            d += 1
        if y > 1:
            primes.append(y)
        ans = 0
        for p in primes:
            s = sum(v for v in a if v % p == 0)
            if s > ans:
                ans = s
        out.append(str(ans))
    print("\n".join(out))

main()
