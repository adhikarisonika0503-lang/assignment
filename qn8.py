
momo_price = 150
momo_qty = 4
pizza_price = 400
pizza_qty = 2
coke_price = 80
coke_qty = 3
momo_total = momo_price * momo_qty
pizza_total = pizza_price * pizza_qty
coke_total = coke_price * coke_qty
print("Momo total: Rs.", (momo_total))
print("Pizza total: Rs.", (pizza_total))
print("Coke total: Rs.", (coke_total))

bill_amount = momo_total + pizza_total + coke_total
print("Original bill: Rs.", (bill_amount))

discount = bill_amount * 10 / 100 if bill_amount > 1000 else 0
print("Discount: Rs.", (discount))

discounted_bill = bill_amount - discount
print("Bill after discount: Rs.", (discounted_bill))

vat = discounted_bill * 13 / 100
print("VAT: Rs.", (vat))

final_bill = discounted_bill + vat
print("Final bill: Rs.", (final_bill))

share = final_bill / 3
print("Each friend pays: Rs.", (share))

money = 2000
ordered_items = ["Momo", "Pizza", "Coke"]

ordered_coke = "Coke" in ordered_items
print("Ordered Coke:", (ordered_coke))

enough_money = money >= final_bill
print("Has enough money:", (enough_money))

amount = 1001
share_amount = amount / 3
print("Rs. 1001 split among 3 people: Rs.", round(share_amount, 2))