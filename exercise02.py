"""
- logic bị sai: hệ thống sử dụng toán tử Or thay vì phải dùng And
Dò luồng thực thi (trace code) với test case: donor_age = 16, donor_weight = 55:
- máy tính kiểm tra điều kiện 16 >= 18(sai) OR 55 >= 50(đúng)
vì có 1 vế đúng và dùng toán tử OR, kết quả sẽ trả về là đúng "đủ điều kiện"
(sai thực tế).

Khác biệt giữa AND vs OR 
And: bắt buộc cả hai vế phải đúng thì kết quả mới đúng.
Or: chỉ cần một trong hai vế đúng thì kết quả đúng luôn.
"""

# Cách sửa: đổi lại toán tử Or thành And trong câu lệnh if
print("---BLOOD DONOR SCREENING SYSTEM---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg)"))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")