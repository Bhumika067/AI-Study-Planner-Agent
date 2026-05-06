# AI Study Planner Agent (Beginner Friendly)

print("===== AI Study Planner =====")

# User input
goal = input("Enter your goal (e.g., Java, Interview, Python): ").lower()
days = int(input("Enter number of days: "))

# Topics database
topics = {
    "java": ["Basics", "OOP", "Collections", "Exception Handling", "Practice"],
    "python": ["Basics", "Functions", "OOP", "Libraries", "Practice"],
    "interview": ["Aptitude", "DSA", "Projects", "HR Questions", "Mock Interview"]
}

# Select topics
if goal in topics:
    selected = topics[goal]
else:
    selected = ["Understand basics", "Learn concepts", "Practice", "Revise"]

# Generate plan
plan = []
for i in range(days):
    topic = selected[i % len(selected)]
    plan.append(f"Day {i+1}: {topic}")

# Output
print("\n Your Study Plan:\n")
for p in plan:
    print(p)

# Save to file
with open("study_plan.txt", "w") as f:
    for p in plan:
        f.write(p + "\n")

print("\n Plan saved to study_plan.txt")