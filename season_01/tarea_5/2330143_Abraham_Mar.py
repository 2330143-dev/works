# case 1
""" Formato de nombre completo"""
full_name = input("Enter full name: ").strip()

if not full_name:
    print("Error: invalid input")
else:
    parts = full_name.split()

    if len(parts) < 2:
        print("Error: invalid input")
    else:
        normalized = " ".join(parts).lower()
        title_case = normalized.title()

        initials = ""
        for p in parts:
            initials += p[0].upper() + "."

        print("Formatted name:", title_case)
        print("Initials:", initials)

#Case 2
""" Validador de email"""
email_text = input("Enter email: ").strip()

if not email_text:
    print("Valid email: False")
elif " " in email_text:
    print("Valid email: False")
elif email_text.count("@") != 1:
    print("Valid email: False")
else:
    at_index = email_text.find("@")
    domain = email_text[at_index + 1:]

    if "." not in domain:
        print("Valid email: False")
    else:
        print("Valid email: True")
        print("Domain:", domain)

#case 3
""" Comprobador de palidromo"""
phrase = input("Enter a phrase: ").strip()

if not phrase:
    print("Error: invalid input")
else:
    cleaned = phrase.lower().replace(" ", "")

    if len(cleaned) < 3:
        print("Error: invalid input")
    else:
        is_palindrome = cleaned == cleaned[::-1]

        print("Is palindrome:", is_palindrome)
        print("Normalized:", cleaned)

#case 4
""" Secuencia de palabras"""
sentence = input("Enter a sentence: ").strip()

if not sentence:
    print("Error: invalid input")
else:
    words = sentence.split()

    if len(words) == 0:
        print("Error: invalid input")
    else:
        shortest = words[0]
        longest = words[0]

        for w in words:
            if len(w) < len(shortest):
                shortest = w
            if len(w) > len(longest):
                longest = w

        print("Word count:", len(words))
        print("First word:", words[0])
        print("Last word:", words[-1])
        print("Shortest word:", shortest)
        print("Longest word:", longest)

#case 5
""" clasificador de seguridad"""
password = input("Enter password: ")

if not password:
    print("Error: invalid input")
else:
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif not ch.isalnum():
            has_symbol = True

    if len(password) < 8:
        strength = "weak"
    elif has_upper and has_lower and has_digit and has_symbol:
        strength = "strong"
    else:
        strength = "medium"

    print("Password strength:", strength)

#case 6
""" Borrador de etiquetas"""
product_name = input("Enter product name: ").strip()

try:
    price_value = float(input("Enter price: "))

    if not product_name or price_value <= 0:
        print("Error: invalid input")
    else:
        base_label = f"Product: {product_name} | Price: ${price_value}"

        if len(base_label) > 30:
            label = base_label[:30]
        else:
            label = base_label + " " * (30 - len(base_label))

        print("Label:", f"\"{label}\"")

except ValueError:
    print("Error: invalid input")
