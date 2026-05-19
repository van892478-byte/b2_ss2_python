print("--- BLOOD DONOR SCREENING SYSTEM ---")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

print("-" * 50)

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    print("Lý do không đủ điều kiện:")
    
    if donor_age < 18:
        print("  - Tuổi hiện tại chưa đạt yêu cầu (Phải từ 18 tuổi trở lên).")
    if donor_weight < 50:
        print("  - Cân nặng hiện tại chưa đạt yêu cầu (Phải từ 50 kg trở lên).")

print("-" * 50)