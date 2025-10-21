# Initialize dictionary to store courses
courses = {}

# Collect course ID and name pairs
while True:
    course_id = input("Enter course ID (or press Enter to finish): ")
    if course_id == "":
        break
    course_name = input("Enter course name: ")
    courses[course_id] = course_name

# Get subject code
subject = input("Enter subject code (e.g., COS): ")

# Display courses matching the subject
print(f"Courses for subject {subject}:")
for course_id, course_name in courses.items():
    if course_id.startswith(subject):
        print(f"{course_id}: {course_name}")