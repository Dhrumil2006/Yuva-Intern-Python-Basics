s1 = float(input("Enter subject 1 marks: "))
s2 = float(input("Enter subject 2 marks: "))
s3 = float(input("Enter subject 3 marks: "))
s4 = float(input("Enter subject 4 marks: "))
s5 = float(input("Enter subject 5 marks: "))

total = s1 + s2 + s3 + s4 + s5
percentage = total / 5

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
