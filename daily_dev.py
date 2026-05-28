import json

with open("lessons.json", "r") as file:
    lessons = json.load(file)


def save_lessons():
    with open("lessons.json", "w") as file:
        json.dump(lessons, file, indent=4)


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
                found = True

                save_lessons()

                print(f"\nLesson {lesson['id']} marked complete.")
                break

        if not found:
            print("\nLesson not found.")

    except ValueError:
        print("\nInvalid lesson number.")


def add_lesson():
    title = input("\nEnter new lesson title: ")

    new_lesson = {
        "id": len(lessons) + 1,
        "title": title,
        "completed": False
    }

    lessons.append(new_lesson)

    save_lessons()

    print("\nNew lesson added!")


def view_progress():
    completed = sum(1 for lesson in lessons if lesson["completed"])

    total = len(lessons)

    print(f"\nProgress: {completed}/{total} lessons completed.")


def main():
    while True:
        print("\n--- Daily Dev Menu ---")
        print("1. View Lessons")
        print("2. Complete Lesson")
        print("3. Add Lesson")
        print("4. View Progress")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            display_lessons()

        elif choice == "2":
            complete_lesson()

        elif choice == "3":
            add_lesson()

        elif choice == "4":
            view_progress()

        elif choice == "5":
            print("\nExiting Daily Dev.")
            break

        else:
            print("\nInvalid choice.")


main()
