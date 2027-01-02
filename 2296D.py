import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    i = 1
    owners = {}

    for _ in range(n):
        user = data[i]
        f = int(data[i + 1])
        i += 2
        for path in data[i:i + f]:
            owners.setdefault(path, set()).add(user)
        i += f

    bad = [path for path, users in owners.items() if len(users) > 1]

    print(len(bad))
    for path in bad:
        print(path)

main()
