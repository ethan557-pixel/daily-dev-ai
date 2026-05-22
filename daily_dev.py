lessons = [
    {"id": 1, "title": "Day 1 - Basic CLI lesson tracker", "completed": True},
    {"id": 2, "title": "Day 2 - Functions and menu loop", "completed": True},
    {"id": 3, "title": "Next - Save progress to a file", "completed": False},
]


def display_lessons():
    print("\nDaily Dev\n")

    for lesson in lessons:
        status = "✅" if lesson["completed"] else "❌"
        print(f"{lesson['id']}. {lesson['title']} - {status}")


def complete_lesson():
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


def main():
    while True:
        print("\nMenu")
        print("1. View Lessons")
        print("2. Complete Lesson")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            display_lessons()

        elif choice == "2":
            complete_lesson()

        elif choice == "3":
            print("\nGood work today. Exiting Daily Dev.")
            break

        else:
            print("\nInvalid choice. Pick 1, 2, or 3.")


main()

  