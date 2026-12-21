a = True
while a:
  n = int(input())
  if n > 0:
    a = False
snt = True
for i in range (2, n):
  if n%i==0:
    snt = False
print (snt)
