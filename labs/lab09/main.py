# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header

# Sammy B
# Course 72473
# Nov 18 2026

def main():
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()
    
    first_name = get_first_name(full_name)   
    print(f"Hi {first_name}, thanks for creating an account.")             
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:     # if there is a space IN the name
            return name     # returns the name inputted
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False           # needs a digit
        cap_letter = False      # needs a capital letter
        password = input("Enter password:        ").strip()
        for char in password:       
            if char.isdigit():      # if it's a digit between 0-9
                digit = True        # then it returns digit to TRUE
            elif char.isupper():    # if any characters in the password are uppercase
                cap_letter = True   # then it switches cap_letter to TRUE
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password
        
if __name__ == "__main__":
    main()
