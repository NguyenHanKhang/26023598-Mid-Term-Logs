def solve():
    n, k = map(int, input().split())
    if (k * 2 - n) % 3 != 0:
        print("NO")
    else:
        print("YES")

solve()