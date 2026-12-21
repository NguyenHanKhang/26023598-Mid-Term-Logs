import math

def giai_phuong_trinh():
    a, b, c = map(float, input().split())
    
    if a == 0:
        if b == 0:
            if c == 0:
                print("Vô số nghiệm")
            else:
                print("Phương trình vô hiệu")
        else:
            x = -c / b
            print(f"Nghiệm x = {x:.2f}")
    else:
        delta = b**2 - 4*a*c
        
        if delta > 0:
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            print(f"Nghiệm x1 = {x1:.2f}, x2 = {x2:.2f}")
        elif delta == 0:
            x = -b / (2 * a)
            print(f"Nghiệm kép x = {x:.2f}")
        else:
            print("Vô số nghiệm")

giai_phuong_trinh()