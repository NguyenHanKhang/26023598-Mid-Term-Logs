def solve():
    n = int(input().strip())
    s = sum(i for i in range(1, n) if n % i == 0)
    if s == n:
        print("0")
    elif s < n:
        print("-1")
    else:
        print("1")

if __name__ == "__main__":
    solve()