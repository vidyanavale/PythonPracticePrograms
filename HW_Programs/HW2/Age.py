#accept the age of 4 persons and display the youngest one.


age_1=int(input("Enter the age of a person 1:"))

age_2=int(input("Enter the age of a person 2:"))

age_3=int(input("Enter the age of a person 3:"))

age_4=int(input("Enter the age of a person 4:"))

youngest_person =min(age_1,age_2,age_3,age_4)
print(f"Youngest persons Age is-{youngest_person}")