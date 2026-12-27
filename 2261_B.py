for _ in range(int(input())):
    input()
    a = list(map(int, input().split()))
    mx, mn = max(a), min(a)
    print(mx | ((1 << (mx ^ mn).bit_length()) - 1))
