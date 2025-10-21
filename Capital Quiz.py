import random

# Dictionary of states and capitals (subset for brevity)
states_capitals = {
    "Alabama": "Montgomery",
    "Alaska": "Juneau",
    "Arizona": "Phoenix",
    "California": "Sacramento",
    "Texas": "Austin"
}

# Initialize counters
correct = 0
incorrect = 0

while True:
    # Randomly select a state
    state = random.choice(list(states_capitals.keys()))
    
    # Get user's answer
    answer = input(f"What is the capital of {state}? (or 'quit' to stop): ")
    
    # Check if user wants to quit
    if answer.lower() == "quit":
        break
    
    # Check if answer is correct
    if answer.strip() == states_capitals[state]:
        print("Correct!")
        correct += 1
    else:
        print(f"Incorrect. The capital of {state} is {states_capitals[state]}.")
        incorrect += 1

# Display final results
print(f"Correct answers: {correct}")
print(f"Incorrect answers: {incorrect}")