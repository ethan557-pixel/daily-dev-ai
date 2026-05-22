lessons = [
    {"id": 1, "title": "Python Basics", "completed": True},
    {"id": 2, "title": "If/Esle logic", "completed": False},
    {"id": 3, "title": "Loops", "completed": False},

]

print("daily dev\n")

for lesson in lessons:
    status =  "✅" if lesson["completed"] else "❌"
    print(f"{lesson['id']}. {lesson['title']} - {status}")
try:
    choice = int(input("\nEnter lesson number to complete: "))

    for lesson in lessons:
        if lesson["id"] == choice:
            lesson["completed"] = True
            print(f"Lesson {lesson['id']} marked as completed!")
            break
except ValueError:
    print("Invalid input. Please enter a valid lesson number.")
print("\nUpdated List:\n")

for lesson in lessons:
    status = "✅" if lesson["completed"] else "❌"
    print(f"{lesson['id']}. {lesson['title']} {status}")

  