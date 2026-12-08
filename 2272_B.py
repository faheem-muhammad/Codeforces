import sys

def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        idx += 1  # skip n
        s1 = data[idx]; s2 = data[idx + 1]
        idx += 2
        tot = s1.count(b'f') + s2.count(b'f')
        out.append(str(tot % 2))
    sys.stdout.write("\n".join(out) + "\n")

main()
