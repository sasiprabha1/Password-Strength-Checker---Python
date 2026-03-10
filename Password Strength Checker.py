
def count_length(password):
    if password == "":
        return 0
    return 1 + count_length(password[1:])

def check_password(password):
    
    has_number = False
    has_upper = False

    for ch in password:   
        if ch.isdigit():
            has_number = True
        if ch.isupper():
            has_upper = True

    length = count_length(password)  

    if length >= 8 and has_number and has_upper:
        return "Strong Password"
    else:
        return "Weak Password"

password = input("Enter password: ")

result = check_password(password)

print(result)
