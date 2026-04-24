def calculate_due_amount(total_bill, amount_paid):
    """
    Calculates the remaining balance.
    """
    balance = total_bill - amount_paid
    return balance
bill = 100.00
payment = 45.50
balance = calculate_due_amount(bill, payment)
print(f"Total Bill: ${bill}")
print(f"Amount Paid: ${payment}")
print(f"Remaining Due: ${balance}")