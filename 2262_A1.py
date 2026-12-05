import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        d = [0] * (n + 2)
        for k in range(1, n + 1):
            x = int(data[pos + k - 1])
            l = x * k
            if l > n:
                continue
            r = (x + 1) * k  # exclusive end
            if r > n + 1:
                r = n + 1
            d[l] += 1
            d[r] -= 1
        pos += n
        cur = 0
        res = []
        for i in range(n):
            cur += d[i]
            if cur == 0:
                res.append(i)
        out.append(str(len(res)))
        out.append(" ".join(map(str, res)))
    sys.stdout.write("\n".join(out) + "\n")

main()
