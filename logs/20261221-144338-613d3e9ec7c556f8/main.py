n = int(input())
a = True
while not n > 0:
  n = int(input())
  if n <= 1:
    a = False
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      a = False
    a = True

if a==True:
  print("True")
elif a==False:
  print("False")
