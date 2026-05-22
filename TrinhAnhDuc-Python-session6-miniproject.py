#Câu 1

price = int(input("Mời nhập giá sản phẩm: "))
quantity = int(input("Mời nhập số lượng sản phẩm: "))
total_price = price * quantity

if total_price >= 1000000:
    discount_price = total_price * 0.9
else:
    discount_price = total_price

print("Tổng giá sau khi giảm giá: ", discount_price)








#Câu 2

password = 123456
attempts = 0

while attempts < 3:
    login = int(input("Mời nhập mật khẩu: "))
    if login == 123456:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu không đúng, vui lòng thử lại.")
        attempts += 1
else:
    print("Bạn đã nhập sai mật khẩu 3 lần, tài khoản bị khóa.")



#Câu 3

total_quantity = 0
container_quantity = int(input("Mời nhập số lượng container: "))

if container_quantity < 0:
    container_quantity = int(input("Số thùng không hợp lệ, mời nhập lại: "))
else:
    for i in range(container_quantity):
        product_each_container = int(input(f"Mời nhập số lượng sản phẩm của container {i+1}: "))
        if product_each_container < 0:
            print("Số sản phẩm không hợp lệ, bỏ qua thùng này.")
        elif product_each_container == 0:
            print("Đã nhập xong, thoát chương trình.")
            break
        else:
            total_quantity += product_each_container
            counted_containers = counted_containers + 1

print("Tổng số lượng sản phẩm: ", total_quantity)
print("Số container đã đếm: ", counted_containers)