"""
Student Grade Management System
A comprehensive system to manage student information, grades, and academic performance.
Features: Add students, record grades, calculate averages, generate reports.
"""

import json
import os
from datetime import datetime

# File to store data persistently
DATA_FILE = "student_grades.json"

def load_data():
    """Load student data from JSON file."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    return {}

def save_data(students):
    """Save student data to JSON file."""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(students, file, indent=4)
        return True
    except Exception as e:
        print(f"❌ Error saving data: {e}")
        return False


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("📚 STUDENT GRADE MANAGEMENT SYSTEM".center(60))
    print("="*60)
    print("\n📌 MAIN MENU:")
    print("1. ➕ Add New Student")
    print("2. 📝 Add/Update Grade")
    print("3. 📊 View Student Report")
    print("4. 📈 View Class Summary")
    print("5. 🔍 Search Student")
    print("6. 🗑️ Remove Student")
    print("7. 💾 Save & Exit")
    print("-"*60)

def add_student(students):
    """Add a new student to the system."""
    print("\n" + "="*50)
    print("➕ ADD NEW STUDENT".center(50))
    print("="*50)
    
    student_id = input("\nEnter Student ID (e.g., S001): ").strip().upper()
    
    if student_id in students:
        print(f"❌ Student with ID {student_id} already exists!")
        return students
    
    name = input("Enter Student Name: ").strip().title()
    if not name:
        print("❌ Name cannot be empty!")
        return students
    
    section = input("Enter Section (BSIT 1V): ").strip().upper()
    if section != "BSIT 1V":
        print("❌ Invalid section! The only allowed section is BSIT 1V.")
        return students
    
    # Initialize student record
    students[student_id] = {
        "name": name,
        "section": section,
        "subjects": {},
        "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    print(f"\n✅ Student {name} (ID: {student_id}) added successfully!")
    return students

def add_or_update_grade(students):
    """Add or update a student's grade in a subject."""
    print("\n" + "="*50)
    print("📝 ADD/UPDATE GRADE".center(50))
    print("="*50)
    
    if not students:
        print("\n❌ No students in the system! Please add a student first.")
        return students
    
    student_id = input("\nEnter Student ID: ").strip().upper()
    
    if student_id not in students:
        print(f"❌ Student with ID {student_id} not found!")
        return students
    
    student = students[student_id]
    print(f"\n👨‍🎓 Student: {student['name']} (Section: {student['section']})")
    
    subject = input("\nEnter Subject Name: ").strip().title()
    if not subject:
        print("❌ Subject cannot be empty!")
        return students
    
    # Input grade with validation
    while True:
        try:
            grade = float(input(f"Enter Grade for {subject} (0-100): "))
            if 0 <= grade <= 100:
                break
            else:
                print("❌ Grade must be between 0 and 100!")
        except ValueError:
            print("❌ Please enter a valid number!")
    
    # Store grade with timestamp
    if subject not in student["subjects"]:
        student["subjects"][subject] = []
    
    grade_entry = {
        "grade": grade,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    student["subjects"][subject].append(grade_entry)
    
    print(f"\n✅ Grade {grade} added for {student['name']} in {subject}!")
    return students

def calculate_average(grades_list):
    """Calculate average from a list of grade entries."""
    if not grades_list:
        return 0
    total = sum(entry["grade"] for entry in grades_list)
    return total / len(grades_list)

def view_student_report(students):
    """Display detailed report for a specific student."""
    print("\n" + "="*50)
    print("📊 STUDENT REPORT".center(50))
    print("="*50)
    
    if not students:
        print("\n❌ No students in the system!")
        return
    
    student_id = input("\nEnter Student ID: ").strip().upper()
    
    if student_id not in students:
        print(f"❌ Student with ID {student_id} not found!")
        return
    
    student = students[student_id]
    
    print("\n" + "-"*50)
    print(f"📋 STUDENT DETAILS".center(50))
    print("-"*50)
    print(f"ID: {student_id}")
    print(f"Name: {student['name']}")
    print(f"Section: {student['section']}")
    print(f"Registered: {student['registration_date']}")
    
    if not student["subjects"]:
        print("\n📌 No grades recorded yet.")
        return
    
    print("\n" + "-"*50)
    print(f"📚 GRADE REPORT".center(50))
    print("-"*50)
    print(f"{'Subject':<20} {'Average':<10} {'Attempts':<10} {'Latest Grade':<10}")
    print("-"*50)
    
    total_average = 0
    subject_count = 0
    
    for subject, grades in student["subjects"].items():
        avg_grade = calculate_average(grades)
        latest_grade = grades[-1]["grade"] if grades else 0
        attempts = len(grades)
        
        print(f"{subject:<20} {avg_grade:>6.2f}     {attempts:<10} {latest_grade:>6.2f}")
        
        total_average += avg_grade
        subject_count += 1
    
    if subject_count > 0:
        overall_avg = total_average / subject_count
        print("-"*50)
        print(f"\n📈 OVERALL AVERAGE: {overall_avg:.2f}")
        
        # Letter grade determination
        if overall_avg >= 90:
            letter_grade = "A+ (Excellent)"
        elif overall_avg >= 80:
            letter_grade = "A (Very Good)"
        elif overall_avg >= 70:
            letter_grade = "B (Good)"
        elif overall_avg >= 60:
            letter_grade = "C (Satisfactory)"
        elif overall_avg >= 50:
            letter_grade = "D (Passing)"
        else:
            letter_grade = "F (Needs Improvement)"
        
        print(f"📊 LETTER GRADE: {letter_grade}")

def view_class_summary(students):
    """Display summary statistics for the entire class."""
    print("\n" + "="*50)
    print("📈 CLASS SUMMARY".center(50))
    print("="*50)
    
    if not students:
        print("\n❌ No students in the system!")
        return
    
    print(f"\n📊 TOTAL STUDENTS: {len(students)}")
    
    # Section distribution
    sections = {}
    for student in students.values():
        section = student.get("section", student.get("grade_level", "BSIT 1V"))
        sections[str(section)] = sections.get(str(section), 0) + 1
    
    print("\n📌 SECTION DISTRIBUTION:")
    for section, count in sorted(sections.items()):
        print(f"   {section}: {count} student(s)")
    
    # Subject performance analysis
    all_subjects = {}
    for student in students.values():
        for subject, grades in student["subjects"].items():
            if subject not in all_subjects:
                all_subjects[subject] = []
            avg = calculate_average(grades)
            all_subjects[subject].append(avg)
    
    if all_subjects:
        print("\n📚 SUBJECT PERFORMANCE (Class Average):")
        print("-"*40)
        for subject, averages in sorted(all_subjects.items()):
            class_avg = sum(averages) / len(averages)
            print(f"{subject:<20}: {class_avg:>6.2f}")
    
    # Top performing students
    student_averages = []
    for student_id, student in students.items():
        if student["subjects"]:
            subject_avgs = [calculate_average(grades) for grades in student["subjects"].values()]
            overall_avg = sum(subject_avgs) / len(subject_avgs)
            student_averages.append((student["name"], overall_avg))
    
    if student_averages:
        student_averages.sort(key=lambda x: x[1], reverse=True)
        print("\n🏆 TOP 3 PERFORMING STUDENTS:")
        for i, (name, avg) in enumerate(student_averages[:3], 1):
            print(f"   {i}. {name}: {avg:.2f}")

def search_student(students):
    """Search for students by name or ID."""
    print("\n" + "="*50)
    print("🔍 SEARCH STUDENT".center(50))
    print("="*50)
    
    if not students:
        print("\n❌ No students in the system!")
        return
    
    search_term = input("\nEnter Student Name or ID to search: ").strip().lower()
    
    results = []
    for student_id, student in students.items():
        if search_term in student["name"].lower() or search_term in student_id.lower():
            results.append((student_id, student))
    
    if not results:
        print(f"\n❌ No students found matching '{search_term}'")
        return
    
    print(f"\n✅ Found {len(results)} matching student(s):")
    print("-"*50)
    for student_id, student in results:
        total_grades = sum(len(grades) for grades in student["subjects"].values())
        print(f"ID: {student_id} | Name: {student['name']} | Section: {student.get('section', student.get('grade_level', 'BSIT 1V'))} | Grades: {total_grades}")

def remove_student(students):
    """Remove a student from the system."""
    print("\n" + "="*50)
    print("🗑️ REMOVE STUDENT".center(50))
    print("="*50)
    
    if not students:
        print("\n❌ No students in the system!")
        return students
    
    student_id = input("\nEnter Student ID to remove: ").strip().upper()
    
    if student_id not in students:
        print(f"❌ Student with ID {student_id} not found!")
        return students
    
    student_name = students[student_id]["name"]
    confirm = input(f"\n⚠️ Are you sure you want to remove {student_name}? (yes/no): ").strip().lower()
    
    if confirm in ['yes', 'y']:
        del students[student_id]
        print(f"\n✅ Student {student_name} removed successfully!")
    else:
        print("\n❌ Removal cancelled.")
    
    return students

def main():
    """Main program loop controlling the grade management system."""
    students = load_data()
    print("\n🔧 Student Grade Management System Initialized...")
    
    while True:
        display_menu()
        choice = input("\n👉 Enter your choice (1-8): ").strip()
        
        if choice == '1':
            students = add_student(students)
        elif choice == '2':
            students = add_or_update_grade(students)
        elif choice == '3':
            view_student_report(students)
        elif choice == '4':
            view_class_summary(students)
        elif choice == '5':
            search_student(students)
        elif choice == '6':
            students = remove_student(students)
        elif choice == '7':
            if save_data(students):
                print("\n💾 Data saved successfully!")
                print("\n👋 Thank you for using Student Grade Management System!")
                break
            else:
                print("\n❌ Failed to save data. Exiting anyway...")
                break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 8.")
        
        input("\n⏎ Press Enter to continue...")

if __name__ == "__main__":
    main() 
