def calculate_total(amount, tax_rate):
    # Bug: no validation for negative amount or invalid tax rate.
    tax = amount * tax_rate / 100
    return amount + tax

def process_payment(customer, amount):
    # Code smell: deeply nested conditions and unclear variable names.
    if customer:
        if amount:
            if amount > 0:
                if amount < 1000000:
                    print("Processing payment for", customer)
                    return True
                else:
                    print("Amount too high")
            else:
                print("Invalid amount")
        else:
            print("Missing amount")
    else:
        print("Missing customer")
    return False

def calculate_discount(amount):
    # Duplicated calculation pattern; also has no boundary validation.
    tax = amount * 18 / 100
    total = amount + tax
    discount = total * 5 / 100
    return total - discount
