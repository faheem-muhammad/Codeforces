import sys
 
def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        m = 2 * n
        v = data[pos:pos + m]
        v = list(map(int, v))
        pos += m
 
        zeros = [i for i in range(m) if v[i] == 0]
        x, y = zeros[0], zeros[1]
 
        def solve(l, r):
            seen = [False] * (n + 2)
            while l >= 0 and r < m and v[l] == v[r]:
                seen[v[l]] = True
                l -= 1
                r += 1
            k = 0
            while seen[k]:
                k += 1
            return k
 
        best = max(
            solve(x, x),
            solve(y, y),
            solve((x + y) // 2, (x + y + 1) // 2),
        )
        out.append(best)
    print("\n".join(map(str, out)))
 
main()
