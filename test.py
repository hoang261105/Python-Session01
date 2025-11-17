age = 25
message = "Bạn năm nay " + str(age) + " tuổi."
print(message) 

# Cú pháp: tên biến + toán tử gán + giá trị
firstNumber = 10
secondNumber = 20
sum = firstNumber + secondNumber

# Nối chuỗi trong python
print(f"Tôi năm nay {age} tuổi. Tôi năm nay 10 tuổi.")

# Ép kiểu dữ liệu
print(str(123))        # Chuyển sang chuỗi

# Kiểm tra kiểu dữ liệu
print(f"Kiểu dữ liệu của biến firstNumber là: {type(firstNumber)}")

numberA = input("Nhập số A: ")
numberB = input("Nhập số B: ")

# print(f"Kiểu dữ liệu của A và B là: {type(numberA) + type(numberB)}")

print(f"{numberA} + {numberB} = {int(numberA) + int(numberB)}")

# Biến trong python
a = 10
b = a
print(f"Địa chỉ của biến a là: {id(a)}")
print(f"Địa chỉ của biến a là: {id(b)}")
print(id(a) == id(b))  # True