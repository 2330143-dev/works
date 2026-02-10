# Case 1
""" Calculo de perimetro y area de un rectangulo"""
print("Rectangle Dimension:")

base_txt= input("base(in): ")
height_txt = input("heigh(in): ")

try:
    base = float(base_txt)
    height = float(height_txt)

    if base and height >0:
        p= int(2*(base+height))
        print (f" The perimeter is: {p}in")
        a= int(base*height)
        print(f"The Area is: {a}in")

    elif base or height <=0:
        print("base and perimeter " \
        "non-existent")

except ValueError:
    print("invalid input")
   
 # ("°;°")   Case 2
"""Clasificación de valores"""

def classify_grade(score):
    if score <0 or score >100:
        return "Imposible"
    #1
    if score>=90:
        grade = "A"
    #2
    elif score >=80:
        grade = "B"
    #3
    elif score >=70:
        grade = "C"
    #4
    elif score >=60:
        grade = "D"
    else:
        grade = "F"

    return grade 

try:
    score = float(input("Enter your escore: "))

    result = classify_grade(score)

    if result == "Imposible":
        print("Invalid input")
    else:
        print("Score",score)
        print("Category",result)
except ValueError:
    print("Invlid input")

# ("°<°") case 3
"""Lusta de funciones"""

def summarize_numbers(numbers_list):
    result = {}

    result["min"] = min(numbers_list)
    result["max"] = max(numbers_list)
    result["average"] = sum(numbers_list) / len(numbers_list)

    return result

numbers_text = input("Enter numbers separated by commas: ").strip()


if not numbers_text:
    print("Error: invalid input")
else:
    try:
        parts = numbers_text.split(",")
        numbers_list = []

        for p in parts:
            num = float(p.strip())
            numbers_list.append(num)

        if len(numbers_list) == 0:
            print("Error: invalid input")
        else:
            summary = summarize_numbers(numbers_list)

            print("Min:", summary["min"])
            print("Max:", summary["max"])
            print("Average:", summary["average"])

    except ValueError:
        print("Error: invalid input")
      
      #  <("^-^")> Case 4
"""lista de descuentos"""

def apply_discount(prices_list, discount_rate):
    discounted_list = []

    for price in prices_list:
        discounted_price = price * (1 - discount_rate)
        discounted_list.append(discounted_price)

    return discounted_list

try:
    prices_text = input("Enter prices separated by commas: ").strip()


    if not prices_text:
        print("Error: invalid input")
    else:
        parts = prices_text.split(",")
        prices_list = []

        
        for p in parts:
            price = float(p.strip())
            if price <= 0:
                raise ValueError
            prices_list.append(price)

        if len(prices_list) == 0:
            print("Error: invalid input")
        else:
            discount_rate = float(input("Enter discount rate (0 to 1): ").strip())

            if discount_rate < 0 or discount_rate > 1:
                print("Error: invalid input")
            else:
                discounted_list = apply_discount(prices_list, discount_rate)

                print("Original prices:", prices_list)
                print("Discounted prices:", discounted_list)

except ValueError:
    print("Error: invalid input")

# (°^°) case 5
"""Saludo coordial"""
print("Welcome in the sistem")

def greet(name, title=""):
   
    name = name.strip()
    title = title.strip()

    
    if not name:
        raise ValueError("Nothin name")

    if title:
        full_name = f"{title} {name}"
    else:
        full_name = name

    
    return f"Hello {full_name}"

t_01 = input("Introduce title: ")
n_01 = input("Introduce name: ")
greeting = greet(f"{t_01} {n_01}") 
print(greeting)

# >(°=°)<  case 6
"""Función factorial """
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

try:
    n = int(input("Introduce the number: "))
    if n < 0 or n > 20:
        print("Error: invalid input")
    else:
        fact = factorial(n)
        print("n:", n)
        print("Factorial:", fact)

except ValueError:
    print("Error: invalid input")
