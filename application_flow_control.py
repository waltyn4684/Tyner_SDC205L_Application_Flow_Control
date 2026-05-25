# Wallace Tyner
# SDC205L - Application Flow Control

from datetime import datetime

# Application title displayed first
print("WallaceTyner's Spreadsheet Automation Menu")

# Storing the menu options inside a dictionary
menu_options = {
    "1": "Input Data",
    "2": "View Current Data",
    "3": "Generate Report"
}

print("Choose a number from the following options")

# Using a for-loop to print the menu items
for option, description in menu_options.items():
    print(option + ".", description)

# Asking the user for input
user_choice = input()

# Checking if the user entered a valid option
if user_choice in menu_options:
    print("You selected", user_choice, "at", datetime.now())
else:
    print("Error: Invalid choice selected.")
