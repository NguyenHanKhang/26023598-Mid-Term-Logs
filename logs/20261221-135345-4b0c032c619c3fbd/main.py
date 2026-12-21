a = int(input())
b = int(input())
c = int(input())

if a == 0:
  if b ==0:
    if c ==0:
      print ("Vo nghiem")
    print ("Vo nghiem")
  else:
    nghiem = -c/b
    print (f"Nghiem x = {nghiem:.2f}")
else:
  delta = (b**2 -4*a*c)
  x1 = ((-b)+delta**0.5)/2a
  x2 = ((-b)-delta**(1/2))/2a
  if x1<x2:
  x1, x2= x2, x1
  print (f"Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}")