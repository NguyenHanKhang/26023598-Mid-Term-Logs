def solve():
    nums = list(map(int, input().split()))
    def f(x):
        return sum(int(c) for c in str(x)), x

nums.sort(key=f)
    print(*nums)

solve()