student = input("Enter student name:")
marks_obtained = float(input("Marks obtained : "))
total_marks = float(input("Total marks : "))

percentage = ( marks_obtained / total_marks) * 100

print(student, "scored", percentage,"%")
