room = int(input("Nhập số phòng: "))
if room <= 0:
    print("Số lượng phòng ko hợp lệ")
else:
    for room_count in range(1, room + 1):
        print(f"\nPhòng {room_count}")
        row = int(input("Nhập số hàng: "))
        seat = int(input("Nhập số ghế trong hàng: "))
        if row <= 0 or seat <= 0:
            print("Số lượng hàng hoặc ghế ko hợp lệ")
            continue
        if row > 10 or seat > 10:
            print("Số lượng hàng hoặc ghế vượt quá giới hạn")
            break
        print("Sơ đồ chỗ ngồi: ")
        for i in range(row):
            for j in range(seat):
                print("*", end=" ")
            print()