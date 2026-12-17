def main():
    for _ in range(int(input())):
        n = int(input())
        a = list(map(int, input().split()))

        L = H = best = a[0]

        for x in a[1:]:
            best = max(best, x + H, x - L)
            L, H = min(x, x + L, x + 2 * L), max(x, x + H, x + 2 * H)

        print(best)

main()
