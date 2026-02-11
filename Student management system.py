#Student management system
import json
import os

#------student class----
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade
        
    def to_dict(self):
        return {
            "Id" : self.student_id,
            "Name" : self.name,
            "Grade" : self.grade
        }
        
#-------student manager class------
class Studentmanager:
    FILE_NAME = "students.json"
    
    def __init__(self):
        self.students = []
        self.load_students()
        
    def load_students(self):
        try:
            if os.path.exists(self.FILE_NAME):
                with open(self.FILE_NAME,"r") as f:
                    data = json.load(f)
                    for item in data:
                        self.students.append(Student(item["id"],item["name"],item["grade"]))
        except Exception as e:
            print("Error Loading file",e)
            
    def save_students(self):
        try:
            with open (self.FILE_NAME,"w") as f:
                json.dump([s.to_dict()for s in self.students],f,indent=4)
        except Exception as e:
            print("Error saving file:", e)
            
    def add_student(self,student_id,name,grade):
        if self.find_student(student_id):
            print("Student ID already exists")
            return
        student= Student(student_id,name,grade)
        self.students.append (student)
        self.save_students()
        print("Student added successfully!") 
        
    def find_student(self,student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    
    def update_student(self, student_id, name, grade):
        student = self.find_student(student_id)
        if not student:
            print("Student not found!")
            return

        student.name = name
        student.grade = grade
        self.save_students()
        print("Student updated successfully!")

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if not student:
            print("Student not found!")
            return

        self.students.remove(student)
        self.save_students()
        print("Student deleted successfully!")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\nStudent List\n")
        #print("-" * 40)
        print(f"{'ID':<10} {'Name':<20} {'Grade':<10}")
        print("-" * 40)

        for s in self.students:
            print(f"{s.student_id:<10} {s.name:<20} {s.grade:<10}")
        print("-" * 40)


# ---------- Main CLI Program ----------
def main():
    manager = Studentmanager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                sid = input("Enter ID: ").strip()
                name = input("Enter Name: ").strip()
                grade = input("Enter Grade: ").strip()
                manager.add_student(sid, name, grade)

            elif choice == "2":
                sid = input("Enter ID to update: ").strip()
                name = input("Enter new Name: ").strip()
                grade = input("Enter new Grade: ").strip()
                manager.update_student(sid, name, grade)

            elif choice == "3":
                sid = input("Enter ID to delete: ").strip()
                manager.delete_student(sid)

            elif choice == "4":
                manager.list_students()

            elif choice == "5":
                print("Exiting program...")
                break

            else:
                print("Invalid option. Try again.")

        except Exception as e:
            print("Unexpected error:", e)


if __name__ == "__main__":
    main()
        
        
                               
                
    
