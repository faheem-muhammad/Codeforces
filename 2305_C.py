import sys

def main():
    data = iter(sys.stdin.buffer.read().split())
    for _ in range(int(next(data))):
        n = int(next(data))
        a = [int(next(data)) for _ in range(n)]
        if any(abs(x - y) > 1 for x, y in zip(a, a[1:])):
            print(-1)
            continue
        b = [10**10] + a + [10**10]
        print(sum(b[i] <= b[i - 1] and b[i] <= b[i + 1] for i in range(1, n + 1)))

main()
