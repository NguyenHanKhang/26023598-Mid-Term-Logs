a = float(input())
b = float(input())
c = float(input())

if a == 0:
  if b ==0:
    if c ==0:
      print ("Vo nghiem")
    print ("Vo nghiem")
  else:
    nghiem = -c/b
    print (f"Nghiem x = {nghiem:.2f}")
else:
  ta = float((b**2 -4*a*c))
  x1 = (-b+ta**0.5)/(2*a)
  x2 = (-b-ta**0.5)/(2*a)
  if int(x1) < int(x2):
    print ("true")
  else:
    print ("false")
    