# print('--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---')
# name_patient = input('Nhập tên bệnh nhân: ')
# weight = input('Nhập cân nặng bệnh nhân: ')

# print('--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---')
# print('Bệnh nhân: ', name_patient)
# print('Cân nặng đã nhập: ', weight)

# trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
# print('CẢNH BÁO - Kiểu dữ liệu đang lưu là: ', type(weight))

# (1) Phân tích lỗi
# Dò luồng thực thi của chương trình (trace code)
# Giải thích đặc điểm của hàm input() trong Python
# Chỉ ra nguyên nhân tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi
# hàm input() của python mặc định của nó là chuỗi nên khi kiểm tra type của weight nó sẽ ra kiểu str

# (2) Sửa lỗi
# Viết lại mã nguồn đúng chuẩn, áp dụng ép kiểu dữ liệu (Type Casting)
# Đảm bảo sau khi sửa, lệnh kiểm tra print(type(cân_nặng)) phải trả về <class 'float'>
print('--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---')
name_patient = input('Nhập tên bệnh nhân: ')
weight = float(input('Nhập cân nặng bệnh nhân: '))

print('--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---')
print('Bệnh nhân: ', name_patient)
print('Cân nặng đã nhập: ', weight)

print('CẢNH BÁO - Kiểu dữ liệu đang lưu là: ', type(weight))