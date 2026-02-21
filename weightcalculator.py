weight=int(input("Tell me your weight in Pound or Kilogram: "))
print(weight)
unit=input("It Pound(pb) or Kilogram(k): ")
print(unit)
if unit=="k":
    print(f"You are {weight*2.206} pounds")

elif unit=="pb":
    print(f"You are {weight/2.206} Kilogram")

else:
    print("Invalid Unit")