import sys

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    out = []
    for _ in range(next(data)):
        n = next(data)
        m = next(data)
        a = [next(data) for _ in range(n)]
        b = [next(data) for _ in range(m)]
        a.sort(reverse=True)
        b.sort(reverse=True)

        acc = 0
        ans = -10**18
        for i in range(min(n, m)):
            x = a[i]
            y = b[i]
            acc += 2 * (x + y)

            v = acc - (x if x < y else y)
            if v > ans:
                ans = v

            if i + 1 < n:
                v = acc + a[i + 1]
                if v > ans:
                    ans = v

            if i + 1 < m:
                v = acc + b[i + 1]
                if v > ans:
                    ans = v

        out.append(ans)

    print("\n".join(map(str, out)))

main()
