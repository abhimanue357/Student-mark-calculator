# Student Marks Calculator
# Calculates total, average, and grade for Mathematics, Python, and Chemistry.

mathematics = float(input("Enter Mathematics marks: "))
python_marks = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = mathematics + python_marks + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\\n----- STUDENT MARKS REPORT -----")
print(f"Mathematics : {mathematics:g}")
print(f"Python      : {python_marks:g}")
print(f"Chemistry   : {chemistry:g}")
print(f"Total Marks : {total:g}")
print(f"Average     : {average:.2f}")
print(f"Grade       : {grade}")
