for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    s = sum(a)
    if s == n:
        print(-1)
    elif s == n - 2 + a[0] + a[-1]:
        print(a[0] + a[-1] - 1)
    else:
        print(s - 1)
