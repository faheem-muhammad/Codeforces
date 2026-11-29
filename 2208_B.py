import sys
import heapq

def main():
    data = sys.stdin.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for _ in range(t):
        n, k, p, m = int(data[idx]), int(data[idx+1]), int(data[idx+2]), int(data[idx+3])
        idx += 4
        a = list(map(int, data[idx:idx+n]))
        idx += n

        heap = a[:k-1]
        heapq.heapify(heap)
        for i in range(k-1, p-1):
            heapq.heappush(heap, a[i])
            m -= heapq.heappop(heap)
        m -= a[p-1]
        if m < 0:
            out.append("0")
            continue

        others = a[:p-1] + a[p:]
        others.sort()
        s = a[p-1] + sum(others[:n-k])
        out.append(str(1 + m // s))
    print("\n".join(out))

main()