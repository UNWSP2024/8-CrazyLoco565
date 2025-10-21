# Get input string (first, middle, last name)
full_name = input("Enter your first, middle, and last name: ").strip()

# Split the string into a list of names
names = full_name.split()

# Check how many names were entered
if len(names) < 2:
    print("Please enter at least a first and last name.")
else:
    # Extract initials safely
    initials = ""

    # Loop through each name and add its first character with a period
    for name in names:
        initials += name[0].upper() + ". "

    # Remove trailing space and display result
    print("Your initials are:", initials.strip())
