student_grades = {}

math_grades = student_grades.get('Alice',{})
math_grades['math'] = 90
print(student_grades)

english_grades = student_grades.setdefault('Alice',{})
english_grades['english'] = 85
print(student_grades)

physed_grades = student_grades.setdefault('Alice',{})
physed_grades['phys ed'] = 40
print(student_grades)
