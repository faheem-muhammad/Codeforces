import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos]); k = int(data[pos + 1]); pos += 2
        a = data[pos:pos + n]
        pos += n
        a = list(map(int, a))
        total = 0
        vec = []
        for i in range(1, n + 1):
            if k <= i <= n - k + 1:
                total += a[i - 1]
            else:
                vec.append(a[i - 1])
        t2 = max(0, len(vec) - (k - 1))
        l, r = 0, len(vec) - 1
        for _ in range(t2):
            total += max(vec[l], vec[r])
            l += 1
            r -= 1
        out.append(str(total))
    print("\n".join(out))

main()
