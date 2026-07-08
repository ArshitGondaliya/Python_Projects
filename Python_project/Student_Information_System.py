# Student Information   
print("\bStudent Information System")                           
name = input("Enter student name: ")
age = int(input("Enter student age: "))
std = input("Enter student Standered: ")
city = input("Enter student city: ")
email = input("Enter student email: ")
phone = int(input("Enter phone number: "))

student_info = {
    "Name" : name,
    "std" : std,
    "Age" : age,
    "City" : city,
    "Email" : email,
    "Phone" : phone
}

print("\n=====================================")
print("        Student Information          ")
print("=====================================\n")

n = input("Enter Name To Print Studen Info :")
if (n == name) :
    print("Student Name : ",student_info["Name"])
    print("Standered : ",student_info["std"])
    print("Age : ",student_info["Age"])
    print("City : ",student_info["City"])
    print("Email : ",student_info["Email"])
    print("Phone : ",student_info["Phone"])