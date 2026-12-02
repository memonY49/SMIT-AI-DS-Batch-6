import csv
# file = open("data.txt","r")

# content = file.read()
# line = file.readline()
# while line != "":
#     print(line)
#     line = file.readline()

# lines = file.readlines()
# linestrip = [line.strip().split(',') for line in lines]
# print(linestrip)


# useremail = input("Enter your email: ")
# userpass = input("Enter your password: ")

# for element in linestrip:
#     if useremail == element[3] and userpass == element[4]:
#         print("Name:",element[0])
#         print("FName:",element[1])
#         print("Phone:",element[2])
#         print("Email:",element[3])
#         break
# else:
#     print("Email and password is incorrect!!!")
# file.close()

# # One line at one time.
# with open("data.csv","a") as file:
#     while True:
#         nextin = input("Do you want to add an other student (y/n): ")
#         if nextin.lower() == 'y':
#             break
#         name = input("Enter your Name: ")
#         fname = input("Enter your FName: ")
#         email = input("Enter your Email: ")
#         password = input("Enter your Password: ")

        
#         file.write(f"{name},{fname},{email},{password}\n")

data = [["yasir2","nawaz","abc@gmail.com","abc123"],
        ["yasir3","nawaz","abc@gmail.com","abc123"],
        ["yasir4","nawaz","abc@gmail.com","abc123"],
        ["yasir5","nawaz","abc@gmail.com","abc123"]]

# strdata = [",".join(line)+"\n" for line in data]

with open("data.csv","a") as file:
    writer = csv.writer(file, lineterminator="\n",delimiter="-")
    writer.writerows(data)
    



