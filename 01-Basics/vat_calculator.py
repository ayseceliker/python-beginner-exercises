price = float(input("Enter product price: "))
vat_rate = float(input("Enter VAT percentage: "))

vat_amount = price * vat_rate / 100
total_price = price + vat_amount

print("VAT amount:", vat_amount)
print("Total price:", total_price)
