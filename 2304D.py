import sys

def main():
    data = sys.stdin.buffer.read().split()
    out = []
    idx = 1
    for _ in range(int(data[0])):
        n = int(data[idx])
        k = int(data[idx + 1])
        s = data[idx + 2]
        idx += 3

        last = s.rfind(b'l')
        cnt = 0
        ans = 0

        for i in range(n - 1):
            c = s[i]
            cost = (c != 119) + (last <= i)  # 119 = 'w'
            if cost <= k:
                length = cnt + k - cost
                if length > i:
                    length = i
                if length > 0 and length + 2 > ans:
                    ans = length + 2
            if c == 111:  # 111 = 'o'
                cnt += 1

        out.append(ans)

    print('\n'.join(map(str, out)))

main()        
