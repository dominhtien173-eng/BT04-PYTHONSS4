import random

lucky_code = random.randint(1, 100)
plays = 1

while plays <= 5:
    number = int(input(f"Lượt đoán {plays} - Nhập số của bạn: "))

    if (number == lucky_code):
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        break
    elif (number > lucky_code):
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")

    plays += 1
if number != lucky_code:
    print("Bạn đã hết lượt")
print("--- TRÒ CHƠI KẾT THÚC ---")