import sys

def main():
    data = sys.stdin.read().split()
    out = []
    for i in range(int(data[0])):
        n = int(data[3*i + 1])
        k = int(data[3*i + 2])
        s = data[3*i + 3]
        z = s.count('0')
        x = min(max(z, n - z) + k, n)
        y = n - x
        out.append(x * (x + 1) // 2 + y * (y + 1) // 2 + 1)
    print('\n'.join(map(str, out)))

main()
