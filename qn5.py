
bill_amount = 4000
is_membership = True

discount = bill_amount >= 5000
print("Discount is available:", (discount))

free_delivery = bill_amount >= 2000
print("Free delivery is available:", (free_delivery))

membership_benefit = is_membership
print("Customer is a member:", (membership_benefit))

any_benefit = discount or free_delivery or membership_benefit
print("Qualifies for at least one benefit:", any_benefit)
