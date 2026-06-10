# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process(data):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for player_records in data:
        name = player_records[0]
        matches = player_records[1]

        try:
            mmr = int(player_records[2])  # Lấy điểm MMR
            bonus = calculate_bonus(matches, mmr)
            print(f'Tuyển thủ {name} nhận được {bonus} RP')

        except IndexError:
            print(f'Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!')
        except ValueError:
            print(f'Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!')

    print('--- HOÀN TẤT ---')

process(data)