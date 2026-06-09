#  Phân tích lỗi 
# String là một kiểu dữ liệu bất biến. Là một khi đối tượng chuỗi đã được tạo ra trong bộ nhớ giá trị của nó không thể bị sửa đổi trực tiếp
# Phương thức .strip() hay .title () . Không thể chỉnh sữa được chuỗi đã khai báo rồi mà chúng tạo ra và trả một bản sao chuỗi mới đã qua xử lý . 
# Để lưu lại giá trị của chuỗi mới sau khi đã chuẩn hóa , chúng ta phải gán ngược lại kết quả đó vào chính biến raw_diagnosis (hoặc một biến mới)
# Phương thúc extend() có chức năng là thêm từng phần tử vào cuối List 
# Thay thế extend() chuỗi chuẩn đoán bệnh vào cuối danh sách mà không phân rã nó , chúng ta phải sử dụng phương thức append()

patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnoses(raw_diagnosis,current_list):
    cleaned_diagnosis = raw_diagnosis.trip().title()
    current_list.append(cleaned_diagnosis)
    
    return current_list
new_diagnosis = " viEm phE QUan"

updated_diagnoses = add_diagnoses(new_diagnosis,patient_diagnoses)

print ("Hồ sơ bệnh án (Các chẩn đoán ):",updated_diagnoses)
    