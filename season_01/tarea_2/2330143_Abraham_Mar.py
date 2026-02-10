#Case 1 (<^.^>)
""" rango de numeros enteros"""
try:
    n = int(input("Enter n: "))

    if n < 1:
        print("Error: invalid input")
    else:
        total_sum = 0
        even_sum = 0

        for i in range(1, n + 1):
            total_sum += i
            if i % 2 == 0:
                even_sum += i

        print("Sum 1..n:", total_sum)
        print("Even sum 1..n:", even_sum)

except ValueError:
    print("Error: invalid input")

#case 2 <°,)^^(,°>
"""Tabla de multiplicar"""
try:
    base = int(input("Enter base: "))
    m = int(input("Enter limit: "))

    if m < 1:
        print("Error: invalid input")
    else:
        for i in range(1, m + 1):
            print(f"{base} x {i} = {base * i}")

except ValueError:
    print("Error: invalid input")

#Case 3 (°~°)
""" Promedio while y sentinel"""
sentinel = -1
total = 0
count = 0

while True:
    user_input = input("Enter a number (-1 to stop): ")

    try:
        number = float(user_input)

        if number == sentinel:
            break
        elif number < 0:
            print("Error: invalid input")
        else:
            total += number
            count += 1

    except ValueError:
        print("Error: invalid input")

if count == 0:
    print("Error: no data")
else:
    average = total / count
    print("Count:", count)
    print("Average:", average)

#Case 4 c[/°w°\])
"""Contraseña seguridad """
PASSWORD = "admin123"
MAX_ATTEMPTS = 3

attempts = 0
success = False

while attempts < MAX_ATTEMPTS:
    user_password = input("Enter password: ")

    if user_password == PASSWORD:
        success = True
        break
    else:
        attempts += 1

if success:
    print("Login success")
else:
    print("Account locked")

#Case 5  (|°-°|)
""" Menu simple"""
counter = 0
option = -1

while option != 0:
    print("\n1) Show greeting")
    print("2) Show current counter value")
    print("3) Increment counter")
    print("0) Exit")

    try:
        option = int(input("Choose an option: "))

        if option == 1:
            print("Hello!")
        elif option == 2:
            print("Counter:", counter)
        elif option == 3:
            counter += 1
            print("Counter incremented")
        elif option == 0:
            print("Bye!")
        else:
            print("Error: invalid option")

    except ValueError:
        print("Error: invalid option")

#Case 6 <(°v°)>
""" impresion de patrones"""
try:
    n = int(input("Enter number of rows: "))

    if n < 1:
        print("Error: invalid input")
    else:
       
        for i in range(1, n + 1):
            line = ""
            for j in range(i):
                line += "*"
            print(line)

        
        for i in range(n, 0, -1):
            line = ""
            for j in range(i):
                line += "*"
            print(line)

except ValueError:
    print("Error: invalid input")

