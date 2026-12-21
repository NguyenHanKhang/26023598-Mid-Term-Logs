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
  a = (-b+delta**(1/2))/2a
  b = (-b-delta**(1/2))/2a
  if a<b:
  a, b= b, a
  print (f"Nghiem x1 = {a:.2f}, x2 = {b:.2f}")