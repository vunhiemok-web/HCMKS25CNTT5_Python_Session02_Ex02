# toán tử logic đang bị sử dụng sai là or
# Nếu donor_age = 16, donor_weight = 55 thì điều kiện là sai nhưng trong code lại đúng
# And là cả hai đều đúng thì đúng còn lại sai, Or là chỉ cần 1 đúng là đúng hết

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
