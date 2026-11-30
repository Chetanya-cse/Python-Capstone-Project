import math

print("----- SCIENTIFIC CALCULATOR -----")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Find Square")
print("6. Find Square Root")
print("7. Sine")
print("8. Cosine")
print("9. Tangent")
print("10. Cotangent")
print("11. Cosecant")
print("12. Secant")
print("13. Logarithm")
print("14. Convert Radians to Degrees")

option = int(input("\nSelect an operation (1-14): "))

if option == 1:
    x = float(input("Enter first value: "))
    y = float(input("Enter second value: "))
    print("Answer:", x + y)

elif option == 2:
    x = float(input("Enter first value: "))
    y = float(input("Enter second value: "))
    print("Answer:", x - y)

elif option == 3:
    x = float(input("Enter first value: "))
    y = float(input("Enter second value: "))
    print("Answer:", x * y)

elif option == 4:
    x = float(input("Enter first value: "))
    y = float(input("Enter second value: "))
    if y == 0:
        print("Error: Division by zero is not possible")
    else:
        print("Answer:", x / y)

elif option == 5:
    num = float(input("Enter a value: "))
    print("Square:", num * num)

elif option == 6:
    num = float(input("Enter a value: "))
    if num < 0:
        print("Error: Negative number not allowed")
    else:
        print("Square Root:", math.sqrt(num))

elif option == 7:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    print("Sine:", math.sin(rad))

elif option == 8:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    print("Cosine:", math.cos(rad))

elif option == 9:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    print("Tangent:", math.tan(rad))

elif option == 10:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    if math.sin(rad) == 0:
        print("Error: Cotangent is undefined")
    else:
        print("Cotangent:", 1 / math.tan(rad))

elif option == 11:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    if math.sin(rad) == 0:
        print("Error: Cosecant is undefined")
    else:
        print("Cosecant:", 1 / math.sin(rad))

elif option == 12:
    angle = float(input("Enter angle in degrees: "))
    rad = math.radians(angle)
    if math.cos(rad) == 0:
        print("Error: Secant is undefined")
    else:
        print("Secant:", 1 / math.cos(rad))

elif option == 13:
    num = float(input("Enter a value: "))
    if num <= 0:
        print("Error: Logarithm is undefined")
    else:
        print("Logarithm:", math.log10(num))

elif option == 14:
    rad = float(input("Enter angle in radians: "))
    print("Angle in degrees:", math.degrees(rad))

else:
    print("Error: Please select a valid option")
