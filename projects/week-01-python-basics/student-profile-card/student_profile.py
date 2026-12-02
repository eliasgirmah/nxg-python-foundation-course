
# Collect student information

full_name = input("\nEnter your full name: ").strip()
course = input("Enter your course name: ").strip()

# Convert name into uppercase and lowercase

uppercase_name = full_name.upper()
lowercase_name = full_name.lower()

# Count characters

character_count = len(full_name)

# Count characters without spaces

characters_without_spaces = len(full_name.replace(" ", ""))

# Extract first and last letters

first_letter = full_name[0]
last_letter = full_name[-1]

# Replace a word in a sentence

original_sentence = "I am learning web development."

updated_sentence = original_sentence.replace("web development", course)

# Generate personalized welcome message

welcome_message = f"Hello, {full_name}! You are learning {course}."

# Display student profile card



print(f"Student Name : {full_name}")
print(f"Uppercase    : {uppercase_name}")
print(f"Lowercase    : {lowercase_name}")


print(f"Characters (including spaces) : {character_count}")
print(f"Characters (excluding spaces) : {characters_without_spaces}")

print(f"First Letter : {first_letter}")
print(f"Last Letter  : {last_letter}")



print(f"Course       : {course}")
print(f"Updated Text : {updated_sentence}")


print(welcome_message)
