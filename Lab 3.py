# Knowledge-Based Course Recommendation System

courses = {
    "Programming": ["Python", "Java", "C++"],
    "AI": ["Artificial Intelligence",
           "Machine Learning", "Deep Learning"],
    "Web": ["HTML", "CSS", "JavaScript"],
    "Data": ["Data Science", "Data Analytics",
             "Database Management"],
    "Cloud": ["Cloud Computing", "AWS", "Azure"]
}

def recommend_course(interest):
    for category in courses:
        if category.lower() == interest.lower():
            return courses[category]
    return []

print("Available Categories:")

for category in courses:
    print(category)

interest = input("\nEnter your interest: ")

recommendations = recommend_course(interest)

if recommendations:
    print("\nRecommended Courses:")

    for course in recommendations:
        print("-", course)
else:
    print("No matching courses found.")
