def snt(n):
  if n <= 1:
    return False
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      return False
    return True

n = int(input().strip())
while not n > 0:
    if snt(n):
        print("True")
    else:
        print("False")
    n = int(input().strip())