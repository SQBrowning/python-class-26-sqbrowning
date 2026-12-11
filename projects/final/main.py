# Starting file for YOUR FINAL PROJECT
# Include your course number, student first and last name, and date in the comment header

# Sammy Browning
# Course 72473
# Nov 25, 2026

# ==========================================================================================
# HUMAN MISSION TO MARS -- ACCOUNT SETUP SYSTEM
# PROJECT OVERVIEW
# All following project requirements must be met ((I) for incomplete and (C) for complete):
    # >I<  Create a CSV file for a Human Mission to Mars Account Setup System
    # >I<  Build a menu system with all of the following functions
        # >I<  Add new human account (save info to CSV file)
        # >I<  List all humans names, email, age, and pod room number
        # >I<  Format list into nice columns
    # >I<  Create search function of humans by last name
        # >I<  List all matches of last name, first name, pod room number, and notes
    # >I<  Create function to display Administrator Human Population Report. It must:
        # >I<  List the account info for all human users
        # >I<  Info displayed: ID number, first/last name, email + password*
            # >I<  Require admin password input before processing request
            # >I<  Leave password in comments
    # >I<  Create delete function for deleting a human from the system
        # >I<  Ensure info is deleted from CSV
    # >I<  Create a bonus function to do one of the following
        # (1)  Special Mission.  Randomly select 2-4 humans to explore new planet.
        # (2)  Alien Abduction.  Randomly select a human marked as ABDUCTED.
        # (3)  Create Your Own.  Radomly select X human(s) for (TBD)

# ===========================================================================================

# CREATE AND OPEN CSV FILE HERE

# PART ONE - SET UP WOMEN OF MARS SYSTEM MENU
# Create function to ADD NEW HUMAN ACCOUNT
# see lab09 for examples
# see Ch 10 notes for reference throughout


# define WomenOfMarsBaseMenu
# open(WomenOfMarsBaseMenu, write)

# PART TWO - Passenger Details
    # Set up a welcome to mars mission message
    # Ask voyager for their first and last name
    # Ask for age
    # Add information to CSV file

# WELCOME MESSAGE
print()
print(50 * "//")
print("Welcome Newcomer! Congratulations on your selection to the Women of Mars Base Assignment!")
print(50 * "//")
print()

# print()
# print(50 * "//")
print("Accessing Systems Main Menu.")
print(50 * "//")
print()

# CREATING SYSTEM MAIN MENU
# LAB 07
import csv

filename = "WOMBmenu.csv"

def write_NewcomerInfo(newcomers):
    print(newcomers)
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(newcomers)

def read_NewcomerInfo(newcomers):
    newcomers = []
    with open(filename, newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            newcomers.append(row)
    return newcomers

def list_NewcomerInfo(newcomers):
    print("First Name\tLast Name\t\tAge")
    # initial code uses 'i' due to inputting integers
    # will look up what to use later
    # use 'l' (el) as a placeholder
    for l in newcomers:
        new = newcomers[l]
        print(str(new[0]), + "\t\t" + str(new[1]), + "\t\t\t" + str(new[2]))

# def get_NewcomerInfo:

# SET UP W.O.M.B. ACCOUNT
def new():
    print("Newcomer. Go to top of code.")
print("Setting up your W.O.M.B. account now.")
print()
yourFirstName = input('What is your first name?   ')
yourLastName = input('What is your last name?   ')
yourAge = input('What is your age?   ')
print('Please check that the following information is correct.')
yourProfileInfo = [yourFirstName, yourLastName, yourAge]
for ProfileInfo in yourProfileInfo:
    print(ProfileInfo)

correct = input("Is the information correct?   y/n   ")
while True:
    if correct.lower() == "y":
        continue
    if correct.lower() == "n":
        print("Restart program and enter the correct information.")
        break







# PART THREE - Assign ID
    # Generate a random ID number for voyager


    # Number should be between 1000 and 9999


# PART FOUR - Assign Email Address
    # Generate email address based off voyager's first/last name + ID number


# PART FIVE - Assign password
    # Randomly generated and secure
    # Min. 8 characters
    # Needs special character, number, and lower + upper case letters



# PART SIX - Assign living pod number
    # Formatting example is as follows
        # Bldg A - 8 slots 1, 2, 3, 4, 5, 6, 7, 8
    # Assume Max. of 20-30 humans living on Mars mission



# PART SEVEN -  Interesting Notes
    # Generate interesting notes about your human


    # Can also be used to track bonus function like ABDUCTED or SPECIAL MISSION

