print("===== Triangle Type Calculator =====")

side1 = float(input("Enter the length of the first side: "))
side2 = float(input("Enter the length of the second side: "))
side3 = float(input("Enter the length of the third side: "))

if (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
    
    if side1 == side2 == side3:
        triangle_type = "Equilateral (متساوي الأضلاع)"
    elif side1 == side2 or side1 == side3 or side2 == side3:
        triangle_type = "Isosceles (متساوي الساقين)"
    else:
        triangle_type = "Scalene (مختلف الأضلاع)"
    
    print(f"The triangle is: {triangle_type}")

else:
    print("These sides cannot form a triangle!")