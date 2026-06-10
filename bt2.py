# I. Phân tích lỗi
# 1. Tại sao dòng lệnh new_prescription.append("Oresol") làm thay đổi cả biến yesterday_prescription?
# Trong Python, phép gán new_prescription = old_prescription không tạo ra một danh sách mới độc lập. Nó chỉ tạo ra một cái nhãn (biến) mới cùng trỏ vào một vùng nhớ (đối tượng) danh sách hiện tại.

# Vì cả hai biến đều dùng chung một vùng nhớ, nên bất kỳ hành động chỉnh sửa nào (như append()) thông qua biến này đều trực tiếp làm thay đổi dữ liệu của biến kia.

# 2. Các cách tạo ra một bản sao (copy) độc lập của List
# Để sao chép một danh sách sang vùng nhớ mới mà không ảnh hưởng đến danh sách cũ, ta có thể dùng các cách sau:

# Sử dụng phương thức .copy(): new_prescription = old_prescription.copy()

# Sử dụng cú pháp slicing [:]: new_prescription = old_prescription[:]

# Sử dụng hàm list(): new_prescription = list(old_prescription)

# 3. Tại sao lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng?
# Kiểu dữ liệu chuỗi (String) trong Python là bất biến (Immutable). Hàm .replace() khi chạy sẽ xử lý và trả về một chuỗi mới hoàn toàn chứ không thể tự chỉnh sửa trực tiếp trên chuỗi ban đầu. Do lập trình viên không gán ngược kết quả trả về này vào vị trí phần tử trong List, chuỗi mới tạo ra bị mất đi và List không thay đổi.

# 4. Cách sửa lại cú pháp cập nhật chuỗi trong List
# Ta cần gán giá trị mới sau khi thay thế đè ngược lại vào vị trí index 0 của danh sách:

# Python
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
II. Mã nguồn sửa đổi
Python
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription
    
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescriptio


























