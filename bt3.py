# input: dữ liệu đầu vào là tên bệnh nhân , mã bệnh nhân , khoa/phòng khám
# output: Hiển thị phiếu khám bệnh điện tử
# các bưước sử lý bài toán : người dùng nhập vào tên bệnh nhân, mã bênh nhân, khoa sau đó hiển thị phiếu khám 
# và lưu ý mã bệnh nhân có ddunhj dạng là BV + 4 số
name = input("Nhập tên bệnh nhân: ")
id = int(input("Nhập mã bệnh nhân: "))
id_room = f"BV{id}"
move_to = input("Nhập khoa/phòng khám: ")
print("Bệnh nhân: ", name , "- Mã ba: ", id_room , "- Chuyển tới: " , move_to)