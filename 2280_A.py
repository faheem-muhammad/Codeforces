for _ in range(int(input())):
    n, k = list(map(int, input().split()))
    a = list(map(lambda x: int(x) % 2, input().split()))
    b = list(map(lambda x: int(x) % 2, input().split()))
 
    if k % 2 == 0:
        print("YES" if a.count(0) <= b.count(0) else "NO")
    else:
        print("YES" if b.count(0) <= a.count(0) else "NO")
