# **Challenge in a different domain: Password strength checker**

# Write a program that:

# 1. **Asks the user to enter a password** (use `input()`).

# 2. **Checks the password** and counts how many of these rules it follows:
#    - Has at least 8 characters long
#    - Has at least one uppercase letter
#    - Has at least one lowercase letter
#    - Has at least one number
#    - Has at least one special character (like !@#$%^&*)

# 3. **Gives a score** (0–5 based on how many rules it passes).

# 4. **Keeps asking** until the user enters a password that passes at least 4 out of 5 rules.

# 5. **Prints the final result:** "Your password is strong! It passes X out of 5 rules."

# **Think about:**
# - How would you loop the `input()` so it keeps asking?
# - How would you check each rule (use `in`, string methods like `.isupper()`, `.isdigit()`)?
# - How would you `break` out of the loop when the password is strong enough?


while True:
    password = input('enter the password: ')
    special_characters = ['!','@','#','$','%','^','&','*','(',')']

    has_uppercase = False
    has_lowercase = False
    has_number = False
    has_special_characters = False

    if len(password)>=8:
        for character in password:
            if  character.isupper():
                has_uppercase = True
            
            if character.islower():
                has_lowercase = True
            
            if character.isdigit() :
                has_number = True
            
            if character in special_characters:
                has_special_characters = True
                
        print("has_uppercase", has_uppercase)

        print("has_lowercase", has_lowercase)

        print("has_number", has_number)

        print("has_special_characters", has_special_characters)
        if has_uppercase and has_lowercase and has_number and has_special_characters:
            print("valid password")
            break
        else:
            print("invalid password")
        
    else: 
        print("enter 8 character long password")
            
