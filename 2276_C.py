t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    p = [0 for i in range(n+1)]
    for i in range(n):
        p[i+1] = (p[i]+a[i]) % k

    ans = 0
    cnt = [0 for i in range(k)]
    for i in range(k+1, n+1):
        cnt[p[i-k-1]] += 1
        ans += cnt[p[i]]

    print(ans)
