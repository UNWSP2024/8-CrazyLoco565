# Get input string
sentence = input("Enter a run-together sentence: ").strip()

# Handle empty input
if not sentence:
    print("You entered an empty string.")
else:
    # Initialize result with the lowercase of the first character
    result = sentence[0].lower()

    # Loop through the rest of the string
    for char in sentence[1:]:
        # If the character is uppercase, add a space before it
        if char.isupper():
            result += " " + char.lower()
        else:
            result += char

    # Print the formatted sentence
    print("Formatted sentence:", result)
