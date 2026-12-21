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
  if x1 > x2:

  

    print (f"Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}")
  if x2 > x1:
    print (f"Nghiem x1 = {x2:.2f}, x2 = {x1:.2f}")