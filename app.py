from user import create_user, get_user
from payment import calculate_total, process_payment
from auth import login
from database import get_connection

# Code smell: global mutable state and unclear naming
data = []
x = 0

def main():
    # Bug: user input is not validated; conversion can crash
    age = int(input("Enter age: "))
    name = input("Enter name: ")

    if age > 0:
        create_user(name, age)

    # Code smell: unused variable
    temp_result = "starting"

    # Bug: get_user may return None; code assumes it always returns a user
    user = get_user(name)
    print("User email:", user["email"])

    # Security hotspot: demo credentials are hardcoded (fake values only)
    login("admin", "DemoPassword123!")

    amount = float(input("Enter payment amount: "))
    total = calculate_total(amount, 18)
    print("Total:", total)
    process_payment(name, total)

if __name__ == "__main__":
    main()
