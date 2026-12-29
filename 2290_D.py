def main():
    for _ in range(int(input())):
        n = int(input())
        s = input().strip()
        need = 0
        for i in range(n // 2):
            u = ord(s[i]) - 97
            v = ord(s[n - 1 - i]) - 97
            need |= abs((1 << v) - (1 << u))
        print(bin(need).count('1'))

main()
