import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos])
        pos += 1
        a = sorted(map(int, data[pos:pos + n]))
        pos += n
        cost = 0
        for i in range(n - 1):
            cost += (a[i + 1] - a[i]) * min(i + 1, n - i - 1)
        out.append(f"{cost} {a[-1] - a[0]}")
    print("\n".join(out))

main()
