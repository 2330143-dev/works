#case 1
"""List to the proct"""
initial_items_text = input("Introduce items (e.g. apple:2,banana:5): ").strip()

if not initial_items_text:
    print("Error: invalid input")
else:
    raw_items = initial_items_text.split(",")

    items_list = []
    for item in raw_items:
        item = item.strip().lower()
        if item:
            product = item.split(":")[0].strip()
            if product:
                items_list.append(product)

    if not items_list:
        print("Error: invalid input")
    else:
        new_item = input("Enter new item: ").strip().lower()
        search_item = input("Enter item to search: ").strip().lower()

        if not new_item or not search_item:
            print("Error: invalid input")
        else:
            items_list.append(new_item)
            is_in_list = search_item in items_list

            print("Items list:", items_list)
            print("Total items:", len(items_list))
            print("Found item:", is_in_list)
# case 2
"""Distancias entre puntos"""
try:
    x1 = float(input("x1: "))
    y1 = float(input("y1: "))
    x2 = float(input("x2: "))
    y2 = float(input("y2: "))

    point_a = (x1, y1)
    point_b = (x2, y2)

    distance = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
    midpoint = ((x1 + x2)/2, (y1 + y2)/2)

    print("Point A:", point_a)
    print("Point B:", point_b)
    print("Distance:", distance)
    print("Midpoint:", midpoint)

except ValueError:
    print("Error: invalid input")

# case 3
"""Catalogo de productos"""
product_prices = {
    "apple": 10.0,
    "banana": 5.0,
    "orange": 8.0,
    "grape": 15.0,
    "carrot": 10.0,
    "letuce": 5.0
}

product_name = input("Enter product name: ").strip().lower()

try:
    quantity = int(input("Enter quantity: "))

    if not product_name or quantity <= 0:
        print("Error: invalid input")
    elif product_name not in product_prices:
        print("Error: product not found")
    else:
        unit_price = product_prices[product_name]
        total = unit_price * quantity

        print("Unit price:", unit_price)
        print("Quantity:", quantity)
        print("Total:", total)

except ValueError:
    print("Error: invalid input")

# case 4
"""Estructura de claificaciones"""
grades = {
    "Alice": [85, 90, 78],
    "Bob": [60, 70, 75],
    "Carlos": [95, 88, 92],
    "Ruby": [60, 80, 100],
    "Jose": [40,70,30],
    "Karla": [70, 80, 75],
    "Mar": [70, 65, 80]
}

student_name = input("Enter student name: ").strip()

if not student_name:
    print("Error: invalid input")
elif student_name not in grades:
    print("Error: student not found")
else:
    student_grades = grades[student_name]

    if len(student_grades) == 0:
        print("Error: no grades available")
    else:
        average = sum(student_grades) / len(student_grades)
        is_passed = average >= 70.0

        print("Grades:", student_grades)
        print("Average:", average)
        print("Passed:", is_passed)

# case 5
""" contador de palabras"""
sentence = input("Enter a sentence: ").strip()

if not sentence:
    print("Error: invalid input")
else:
    for ch in ".,!?;:":
        sentence = sentence.replace(ch, "")

    words_list = sentence.lower().split()

    if not words_list:
        print("Error: invalid input")
    else:
        freq_dict = {}

        for word in words_list:
            if word in freq_dict:
                freq_dict[word] += 1
            else:
                freq_dict[word] = 1

        most_common = None
        max_count = 0
        for word in freq_dict:
            if freq_dict[word] > max_count:
                max_count = freq_dict[word]
                most_common = word

        print("Words list:", words_list)
        print("Frequencies:", freq_dict)
        print("Most common word:", most_common)

# case 6
"""Agendaa de telefono"""
contacts = {
    "Alice": "1234567890",
    "Bob": "9876543210",
    "Carlos": "5551234567"
}

action_text = input("Enter action (ADD, SEARCH, DELETE): ").strip().upper()

if action_text not in ["ADD", "SEARCH", "DELETE"]:
    print("Error: invalid action")
else:
    name = input("Enter name: ").strip().title()

    if not name:
        print("Error: invalid name")
    else:
        if action_text == "ADD":
            phone = input("Enter phone: ").strip()
            if not phone:
                print("Error: invalid phone")
            else:
                contacts[name] = phone
                print("Contact saved:", name, phone)

        elif action_text == "SEARCH":
            if name in contacts:
                print("Phone:", contacts[name])
            else:
                print("Error: contact not found")

        elif action_text == "DELETE":
            if name in contacts:
                contacts.pop(name)
                print("Contact deleted:", name)
            else:
                print("Error: contact not found")
