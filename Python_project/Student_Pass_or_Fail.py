# Calcuate Student Marks And Deside student Are PASS Or FAIL
print("========== Student Result ==========\n")
Name = input("Enter Student Name: ")

marks1 = int(input("Enter Subjact1 mark: "))
marks2 = int(input("Enter Subjact2 mark: "))
marks3 = int(input("Enter Subjact3 mark: "))
marks4 = int(input("Enter Subjact4 mark: "))
marks5 = int(input("Enter Subjact5 mark: "))
marks6 = int(input("Enter Subjact6 mark: "))
marks7 = int(input("Enter Subjact7 mark: "))

total_marks = (marks1 + marks2 + marks3 + marks4 + marks5 + marks6 + marks7)

Percentage = ((100*total_marks)/700)

if (marks1 < 0 or marks1 > 100 or
    marks2 < 0 or marks2 > 100 or
    marks3 < 0 or marks3 > 100 or
    marks4 < 0 or marks4 > 100 or
    marks5 < 0 or marks5 > 100 or
    marks6 < 0 or marks6 > 100 or
    marks7 < 0 or marks7 > 100):
    print("Please enter marks Between 1 to 100 Numbers!")

elif (marks1 >= 33 and marks2 >= 33 and marks3 >= 33 and
    marks4 >= 33 and marks5 >= 33 and marks6 >= 33 and marks7 >= 33):
    print("\n========== RESULT ==========")
    print("Student Name :", Name)
    print("Total marks  :", total_marks, "/700")
    print(f"Percentage   : {Percentage:.2f}%")

    print("Result       : PASS")

else :
    print("\n========== RESULT ==========")
    print("Student Name :", Name)
    print("Total marks  :", total_marks, "/700")
    print(f"Percentage   : {Percentage:.2f}%")

    print("Result       : FAIL ")
