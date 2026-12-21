a = float(input())
b = float(input())
c = float(input())
if a == 0:
    if b == 0:
        if c == 0:
            print("Vo so nghiem")
        else:
            print("Vo nghiem")
    else:
        x = -c / b
        print(f"Nghiem x = {x:.2f}")
else:
    delta = b**2 - 4*a*c
    if delta > 0:
      x1 = (-b + delta**(1/2)) / (2 * a)
      x2 = (-b + delta**(1/2)) / (2 * a)
      
      if x1<x2: #tại sao lại ko so sánh huuhu
        print(f"Nghiem x1 = {x2:.2f}, x2 = {x1:.2f}")
      else:
        print(f"Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}")
        
    elif delta == 0:
      x = -b / (2 * a)
      print(f"Nghiem kep x = {x:.2f}")
    else:
      print("Vo so nghiem")

