""" 
Lỗi IndexError ở r = p[2]: Do SofM chỉ có 2 phần tử ("SofM", "100"),
không có phần tử thứ 3 ở vị trí số 2. Khi gọi p[2] máy sẽ báo lỗi và sập. Levi có đủ 3 phần tử nên chạy được.

"Optimus" làm sập chương trình ở dòng nào? Lỗi gì?: Sập ở dòng ép kiểu số nguyên (int()).
Tên lỗi in ra là ValueError vì máy không thể đổi chữ "hai ngàn" thành số được.

Ý nghĩa lệnh print("Đang xử lý:", p)
Giúp ta nhìn thấy ngay dòng dữ liệu của tuyển thủ cuối cùng đang chạy trước khi máy bị sập, từ đó biết chính xác ai bị lỗi để sửa.
"""
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5") 
]


def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for x in ds:
        n = x[0]
        k = x[1]
        d = x[2]
        a = x[3]
        
        try:
            k = int(k)
            d = int(d)
            a = int(a)

            kda = (k + a) / d
            print("Tuyển thủ", n, "có chỉ số KDA là:", kda)
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {n}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {n}: Lỗi dữ liệu không hợp lệ!")
            continue 

# Chạy hệ thống
tinh_toan(data)