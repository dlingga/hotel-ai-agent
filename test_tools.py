from tools import check_late_checkout_availability, calculate_late_checkout_fee

availability = check_late_checkout_availability("BK123")
pricing = calculate_late_checkout_fee(2)

print("Availability:", availability)
print("Pricing:", pricing)