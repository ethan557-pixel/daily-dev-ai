from flask import sessions

lessons = [
    {"id": 1, "title": "Intro to Python", "completed": False},
    {"id": 2, "title": "Flask Basics", "completed": False},
    {"id": 3, "title": "APIs and Routes", "completed": False},
]

def display_lessons(lessons):
    print("\nDaily Dev\n")

    for lesson in lessons:
        status = "✅" if lesson["completed"] else "❌"
        print(f"{lesson['id']}. {lesson['title']} - {status}")


def complete_lesson(lessons):

    try:
        choice = int(input("\nEnter lesson number to complete: "))

        found = False

        for lesson in lessons:
            if lesson["id"] == choice:
                lesson["completed"] = True
                print(f"\nLesson {lesson['id']} marked complete.")
                found = True
                break

        if not found:
            print("\nLesson not found.")
    except ValueError:
        print("\nInvalid lesson number.")

    return lessons


def main():
    while True:
        print("\nMenu")
        print("1. View Lessons")
        print("2. Complete Lessons")
        print("3.  Exit")

        choice = input("\nChoose an option:  ")

        if choice == "1":
            display_lessons(lessons)

        elif choice == "2":
            complete_lesson(lessons)
        elif choice == "3":
            print("\nGood work today. Exiting Daily Dev.")
            break

        else:
            print("\nInvalid choice. Pick 1, 2, or 3.")


main()
