# # # marks = float(input("enter marks "))

# # # def result():
# # #     if marks >= 20:
# # #         return "pass"
# # #     elif marks >= 5:
# # #         return "just pass"
# # #     else:
# # #         return "fail"
    
# # # student = result()

# # # print(student)

# # count=10

# # while count <= 20:
# #     print("number: ",count)
# #     count +=1

# for k in range(2,10):
#     if k==5:
#         break
#     print(k)

# is_male =True
# is_tall = False

# if is_male and is_tall:
#     print("you are a tall male")
# elif is_male and not is_tall:
#     print("you are a short male")
# elif not(is_male) and is_tall:
#     print("you are not a male but tall")
# else:
#     print("you are neither a male nor a tall")

# def max_nums(num1,num2,num3):
#     if num1 >= num2 and num1 >= num3:
#         return num1
#     elif num2>=num1 and num2>=num3:
#         return num2
#     else:
#         return num3
# print(max_nums(2,8,10))

biodata={
    "name": "yashab",
    "address": "abc road",
    "gender": "male",
    "contact": "12345"
}

print(biodata.get("name"))