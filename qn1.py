noodles_qty = 3
noodles_price = 25
juice_qty = 2
juice_price = 80
biscuit_qty = 1
biscuit_price = 120
noodles_total = noodles_qty * noodles_price
juice_total = juice_qty * juice_price
biscuit_total = biscuit_qty * biscuit_price
print("noodles total is: Rs.", (noodles_total))
print("juice total is: Rs.", (juice_total))
print("biscuit total is: Rs.", (biscuit_total))

grand_total = noodles_total + juice_total + biscuit_total
print("grand total is: Rs.", (grand_total))

money = 500
remaining = max(0, money - grand_total)
shortage = max(0, grand_total - money)

status = "The customer can pay." if money >= grand_total else "The customer cannot pay."
print(status)
print("Remaining money: Rs.", (remaining))
print("Money short: Rs.", (shortage))



