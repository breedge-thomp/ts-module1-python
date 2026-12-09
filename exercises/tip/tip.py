def dollars_to_float(d):
    return float(d.replace("$", ""))

def percent_to_float(p):
    return float(p.replace("%", ""))

dollars = input("How much was the meal? ")
percent = input("What percentage would you like to tip? ")

meal_cost = dollars_to_float(dollars)
tip_percentage = percent_to_float(percent)

tip = meal_cost * tip_percentage / 100

print(f"Leave ${tip:.2f}")