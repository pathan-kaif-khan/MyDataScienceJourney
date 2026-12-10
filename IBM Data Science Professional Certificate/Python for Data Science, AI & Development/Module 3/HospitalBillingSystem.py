# Hospital Billing System

ROOM_CHARGE = 2000
DOCTOR_FEE = 1500
LAB_TEST_CHARGE = 300
DISCOUNT_RATE = 10
DISCOUNT_LIMIT = 10000

# Patient Details
days = int(input("Enter number of days: "))
lab_tests = int(input("Enter number of lab tests: "))
medicine_charges = float(input("Enter medicine charges: "))

# Calculate Total Bill
room_charges = ROOM_CHARGE * days
lab_charges = LAB_TEST_CHARGE * lab_tests

total_bill = room_charges + DOCTOR_FEE + lab_charges + medicine_charges

# Apply Discount
if total_bill > DISCOUNT_LIMIT:
    discount = total_bill * DISCOUNT_RATE / 100
else:
    discount = 0

# Final Bill
final_bill = total_bill - discount

# Display Bill
print("\n========== HOSPITAL BILL ==========")
print(f"Room Charges     : ₹{room_charges:.2f}")
print(f"Doctor Fee       : ₹{DOCTOR_FEE:.2f}")
print(f"Lab Charges      : ₹{lab_charges:.2f}")
print(f"Medicine Charges : ₹{medicine_charges:.2f}")
print("-----------------------------------")
print(f"Total Bill       : ₹{total_bill:.2f}")
print(f"Discount         : ₹{discount:.2f}")
print(f"Final Bill       : ₹{final_bill:.2f}")
print("===================================")
