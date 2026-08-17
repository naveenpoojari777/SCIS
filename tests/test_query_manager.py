from database.query_manager import *

print()

print("Total Claims :", get_total_claims())

print("Bill Items :", get_total_bill_items())

print("Total Amount :", get_total_amount())

print()

print(hospital_summary())

print()

print(insurance_summary())

print()

print(corporate_summary())