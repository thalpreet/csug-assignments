"""Course Information System

Looks up the room number, instructor, and meeting time for a course
using three dictionaries keyed by course number.
"""

# Step 1: Three dictionaries, each keyed by course number
room_numbers = {
    "CSC101": "3004",
    "CSC102": "4501",
    "CSC103": "6755",
    "NET110": "1244",
    "COM241": "1411",
}

instructors = {
    "CSC101": "Haynes",
    "CSC102": "Alvarado",
    "CSC103": "Rich",
    "NET110": "Burke",
    "COM241": "Lee",
}

meeting_times = {
    "CSC101": "8:00 a.m.",
    "CSC102": "9:00 a.m.",
    "CSC103": "10:00 a.m.",
    "NET110": "11:00 a.m.",
    "COM241": "1:00 p.m.",
}


def main():
    print("Welcome to the Course Information System")

    # Step 2: Input
    course_number = input("Enter a course number (e.g., CSC101): ").strip().upper()

    # Retrieval and output
    if course_number in room_numbers:
        print(f"\nCourse:       {course_number}")
        print(f"Room Number:  {room_numbers[course_number]}")
        print(f"Instructor:   {instructors[course_number]}")
        print(f"Meeting Time: {meeting_times[course_number]}")
    else:
        print(f"\nSorry, '{course_number}' was not found. "
              "Please check the course number and try again.")


if __name__ == "__main__":
    main()
