students = 52
studentsper_bench = 3

full_benches = students // studentsper_bench
print("Benches are completely full:", (full_benches))

left_students = students % studentsper_bench
print("Students are left over:", (left_students))

additional_students = (studentsper_bench - left_students) % studentsper_bench
print("Additional students are needed:", additional_students)