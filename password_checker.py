
print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter a sample password: ")

while password == "":
    print("Password cannot be empty!")
    password = input("Enter a sample password: ")

# Check password length
has_length = len(password) >= 8

# Initially, assume all character types are absent
has_uppercase = False
has_lowercase = False
has_number = False
has_special = False

# Check every character
for character in password:

    if character.isupper():
        has_uppercase = True

    elif character.islower():
        has_lowercase = True

    elif character.isdigit():
        has_number = True

    else:
        has_special = True

print("\n===== PASSWORD REQUIREMENTS =====")

print("Length (8+):", "Passed" if has_length else "Failed")
print("Uppercase:", "Passed" if has_uppercase else "Failed")
print("Lowercase:", "Passed" if has_lowercase else "Failed")
print("Number:", "Passed" if has_number else "Failed")
print("Special character:", "Passed" if has_special else "Failed")

# Calculate password score
score = 0

if has_length:
    score += 1

if has_uppercase:
    score += 1

if has_lowercase:
    score += 1

if has_number:
    score += 1

if has_special:
    score += 1

# Display password strength
print("\n===== PASSWORD STRENGTH =====")
print("Your score:", score, "/ 5")

if score <= 2:
    print("Password Strength: Weak")

elif score <= 4:
    print("Password Strength: Moderate")

else:
    print("Password Strength: Strong")
    