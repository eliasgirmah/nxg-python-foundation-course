
# =====================================================
# PROJECT: COURSE MANAGEMENT & SCORE ANALYZER
# ORGANIZATION: NXG TECH ACADEMY
# TOPIC: PYTHON LISTS
# =====================================================

# STEP 1: Create a list of five courses

courses = [
    "Python Programming",
    "Web Development",
    "Database Management",
    "Cybersecurity",
    "Data Analysis"
]

# Display the third course

third_course = courses[2]

print("Third Course:", third_course)

# STEP 2: Add a sixth course

courses.append("Artificial Intelligence")

# Remove the first course

courses.pop(0)

# STEP 3: Sort courses alphabetically

courses.sort()

# STEP 4: Create a list of five student scores

scores = [85, 92, 78, 88, 95]

# STEP 5: Calculate score statistics

highest_score = max(scores)
lowest_score = min(scores)
total_score = sum(scores)

# STEP 6: Calculate average score

average_score = sum(scores) / len(scores)

# STEP 7: Display course management report

print("\n" + "=" * 55)
print("NXG TECH ACADEMY".center(55))
print("COURSE MANAGEMENT REPORT".center(55))
print("=" * 55)

print("\nAVAILABLE COURSES")

for course in courses:
    print("-", course)

print("\n" + "-" * 55)

print("STUDENT SCORE ANALYSIS".center(55))

print("-" * 55)

print("Student Scores:", scores)

print(f"Highest Score : {highest_score}")
print(f"Lowest Score  : {lowest_score}")
print(f"Total Score   : {total_score}")
print(f"Average Score : {average_score:.2f}")

print("=" * 55)
print("LEARNING BY BUILDING. BUILDING BY PRACTICING.".center(55))
print("=" * 55)
