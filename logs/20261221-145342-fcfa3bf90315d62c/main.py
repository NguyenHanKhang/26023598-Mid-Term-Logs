def snt(n):
  if n <= 1:
    return False
  else:
    for i in range(2, int(n**0.5) + 1):
      if n % i == 0:
        return False
      return True

n = int(input())
while not n > 0:
  n = int(input())

if snt(n)==True:
  print("True")
elif snt(n)==False:
  print("False")
