# This file will contain the interest calculation logic.

def calculate_simple_interest(principal, rate, time):
    """
    Calculates simple interest.

    Args:
        principal: The initial amount of money.
        rate: The annual interest rate (as a decimal).
        time: The time the money is invested for in years.

    Returns:
        The calculated simple interest.
    """
    return principal * rate * time

def calculate_compound_interest(principal, rate, time, n=1):
    """
    Calculates compound interest.

    Args:
        principal: The initial amount of money.
        rate: The annual interest rate (as a decimal).
        time: The time the money is invested for in years.
        n: The number of times that interest is compounded per year.

    Returns:
        The calculated future value of the investment.
    """
    return principal * (1 + rate / n) ** (n * time)

def main():
    """Main function to run the interest calculator."""
    print("Welcome to the Interest Calculator!")

    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the annual interest rate (as a decimal, e.g., 0.05 for 5%): "))
    time = float(input("Enter the investment time in years: "))

    print("\nSelect the type of calculation:")
    print("1. Simple Interest")
    print("2. Compound Interest")
    print("3. Investment Growth Projection (Compounded Annually)")
    print("4. Financial Goal Calculator (Compounded Annually)")
    print("5. Simple vs. Compound Interest Comparison")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        interest = calculate_simple_interest(principal, rate, time)
        total_amount = principal + interest
        print(f"\nSimple Interest: ${interest:.2f}")
        print(f"Total Amount after {time} years: ${total_amount:.2f}")

    elif choice == '2':
        n = int(input("Enter the number of times interest is compounded per year: "))
        future_value = calculate_compound_interest(principal, rate, time, n)
        interest = future_value - principal
        print(f"\nCompound Interest Earned: ${interest:.2f}")
        print(f"Future Value after {time} years: ${future_value:.2f}")

    elif choice == '3':
        print("\n--- Investment Growth Projection (Compounded Annually) ---")
        current_amount = principal
        for year in range(1, int(time) + 1):
            current_amount = calculate_compound_interest(principal, rate, year)
            print(f"Year {year}: ${current_amount:.2f}")

    elif choice == '4':
        goal = float(input("Enter your financial goal amount: "))
        years_to_goal = 0
        current_amount = principal
        while current_amount < goal:
            years_to_goal += 1
            current_amount = calculate_compound_interest(principal, rate, years_to_goal)
            if years_to_goal > 1000: # Safety break
                print("\nIt will take over 1000 years to reach your goal.")
                break
        else:
             print(f"\nIt will take approximately {years_to_goal} years to reach your goal of ${goal:.2f}.")

    elif choice == '5':
        print("\n--- Simple vs. Compound Interest Comparison (Compounded Annually) ---")
        simple_interest = calculate_simple_interest(principal, rate, time)
        simple_total = principal + simple_interest

        compound_future_value = calculate_compound_interest(principal, rate, time)
        compound_interest = compound_future_value - principal

        print(f"\nAfter {time} years:")
        print(f"Simple Interest Earnings: ${simple_interest:.2f} (Total: ${simple_total:.2f})")
        print(f"Compound Interest Earnings: ${compound_interest:.2f} (Total: ${compound_future_value:.2f})")
        print(f"Difference: ${compound_interest - simple_interest:.2f}")

    else:
        print("Invalid choice. Please run the program again and select a valid option.")


if __name__ == "__main__":
    main()