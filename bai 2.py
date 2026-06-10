# # Dữ liệu từ API: (Tên, Số trận, MMR)
# data = [
#     ("Levi", 120, 2500),      # Dữ liệu chuẩn
#     ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
#     ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
# ]

# # Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
# def process(ds):
#     print("--- BẢNG TÍNH THƯỞNG RP ---")
#     for p in ds:
#         t = p[0]
#         m = p[1]
#         r = p[2]  # Lấy điểm MMR
        
#         # Tính toán tiền thưởng
#         b = (m * 10) + (int(r) * 0.5)
#         print("Tuyển thủ", t, "nhận được", b, "RP")

# # Chạy hệ thống
# process(data)
""" 
Phân tích lỗi 
    tuple index out of range ở dòng r = p[2]
    => do nhập thiếu giá trị mmr nên khi lấy thì không lấy giá trị nào
    cũng như là ngoài phạm vi
    2 Giả sử như ban tổ chức sửa lại dữ liệu của SofM 
    để chương trình chạy được 
    => nhưng chương trình vẫn lỗi vì 
    => Optimus do mmr để là str không phải là số 
    => gây ra lỗi vì khi ép kiểu int thì lỗi  =>
    3. Nếu tôi chèn thêm print("Đang xử lý: ", p) ngay dưới dòng for để có
    thể biết được người nào đang bị lỗi cũng như có thể sửa lại và thêm rằng buộc cho phần tử
    Các tên biến nên đổi tên cho hợp lệ
    ds = players  
    p = player
    t = player_name
    m = player_matchs
    r = player_mmr
    b = bonus_point
    
    Sửa code
"""
# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches, mmr):
    try:
        result_point = (matches * 10) + (mmr * 0.5)
    except Exception:
        return "Lỗi - Dữ liệu MMR không hợp lệ!"
    else:
        return f"nhận được {result_point} RP"
                

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process(players):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for player in players:
        try:
            player_name = player[0]
            player_matchs = player[1]
            player_mmr = player[2]  # Lấy điểm MMR
        except IndexError:
            bonus_point = "Hồ sơ bị thiếu thông tin !"
        else:
            bonus_point = calculate_bonus(player_matchs, player_mmr)
        # Tính toán tiền thưởng
        print("Tuyển thủ", player_name + ":", bonus_point)
    print("--- HOÀN TẤT ---")

# Chạy hệ thống
process(data)