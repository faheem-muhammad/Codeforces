import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0]); idx = 1
    cyc = {4: 0, 16: 1, 37: 2, 58: 3, 89: 4, 145: 5, 42: 6, 20: 7}
    out = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        cnt = [0] * 9
        for i in range(n):
            x = int(data[idx + i])
            s = 0
            while True:
                if x == 1:
                    cnt[8] += 1
                    break
                if x in cyc:
                    cnt[(cyc[x] - s) % 8] += 1
                    break
                y = 0
                while x:
                    r = x % 10
                    y += r * r
                    x //= 10
                x = y
                s += 1
        idx += n
        out.append(str(sum(c * (c - 1) // 2 for c in cnt)))
    print("\n".join(out))

main()
