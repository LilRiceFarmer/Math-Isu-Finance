import matplotlib.pyplot as plt
import math

def get_input(prompt, is_numeric=True):
    """Helper to handle inputs and allow 'done' to advance sections."""
    while True:
        user_input = input(prompt).strip().lower()
        if user_input == 'done': return 'done'
        if not is_numeric: return user_input
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a number or type 'done'.")

def select_frequency(item_name):
    """Calculates monthly value regardless of how the user is paid/billed."""
    print(f"\n--- Frequency for {item_name} ---")
    print(" 1. Weekly | 2. Bi-Weekly | 3. Monthly | 4. Yearly")
    choice = get_input("Select (1-4): ")
    amount = get_input(f"Enter the $ amount for {item_name}: ")
    
    if choice == 1: return amount * 4.33
    if choice == 2: return amount * 2.16
    if choice == 3: return amount
    if choice == 4: return amount / 12
    return amount

def get_expense_category(category_name):
    """Dynamic loop for adding infinite expenses to a category."""
    cat_dict = {}
    print(f"\n>>> SECTION: {category_name}")
    print(f"List your items. Type 'done' when this section is complete.")
    while True:
        name = get_input(f"Enter {category_name} item name: ", is_numeric=False)
        if name == 'done': break
        cat_dict[name] = select_frequency(name)
    return cat_dict

def run_master_financial_simulator():
    print("="*65)
    print("ISU ARTIFACT 3")
    print("="*65)

    # 1. INCOME
    monthly_income = select_frequency("Total Net Income (Take-home)")

    # 2. CATEGORIES
    needs = get_expense_category("NON-DISCRETIONARY COSTS (Needs)")
    wants = get_expense_category("DISCRETIONARY COSTS (Wants)")

    # 3. BANKING + GOALS
    print("\n" + "="*20 + " BANKING AND GOALS " + "="*20)
    current_savings = get_input("Current Savings/Bank Balance: $")
    annual_yield = get_input("Annual Interest Rate on Savings (e.g. 0.05 for 5%): ")
    
    # Retirement goal calculator in million
    target_millions = get_input("Enter your retirement goal in millions (e.g. 2.5 for $2.5M): ")
    retirement_goal = target_millions * 1_000_000
    
    asset_name = get_input("Asset to track (e.g., Car/Investment): ", is_numeric=False)
    asset_value = get_input(f"Current value of {asset_name}: $")
    asset_rate = get_input(f"Annual rate of change (e.g. -0.15 for depreciation): ")

    #  sum logic
    total_needs = sum(needs.values())
    total_wants = sum(wants.values())
    total_expenses = total_needs + total_wants
    monthly_surplus = monthly_income - total_expenses
    
    # Retirement Math
    r = annual_yield / 12 
    P = current_savings
    PMT = monthly_surplus
    
    try:
        if PMT <= 0 and (P * r) <= 0:
            months_to_goal = float('inf')
        else:
            # Formula: n = log((FV*r + PMT) / (P*r + PMT)) / log(1 + r)
            n = math.log((retirement_goal * r + PMT) / (P * r + PMT)) / math.log(1 + r)
            months_to_goal = round(n)
    except:
        months_to_goal = float('inf')

    # 5 year data generation
    years = list(range(0, 6))
    balance_history = []
    for y in years:
        m = y * 12
        if r == 0:
            val = P + (PMT * m)
        else:
            val = P * (1+r)**m + PMT * (((1+r)**m - 1) / r)
        balance_history.append(val)

    #  final report
    print("\n "" Final Report ")
    print(f"Total Needs: ${total_needs:,.2f} | Total Wants: ${total_wants:,.2f}")
    print(f"Monthly Savings/Surplus: ${monthly_surplus:,.2f}")
    
    if months_to_goal != float('inf') and months_to_goal > 0:
        print(f"Time to hit ${retirement_goal:,.0f}: {months_to_goal // 12} years")
    else:
        print(f"Goal of ${retirement_goal:,.0f}: Unreachable with current budget.")
    
    print(f"Future {asset_name} value (5yr): ${asset_value * (1 + asset_rate)**5:,.2f}")

    #  CHART GENERATION
    
    #  Bar Chart comparison
    plt.figure(figsize=(10, 5))
    plt.bar(['Income', 'Needs', 'Wants', 'Savings'], 
            [monthly_income, total_needs, total_wants, max(0, monthly_surplus)], 
            color=['#2ecc71', '#e67e22', '#e74c3c', '#3498db'])
    plt.title("Monthly Financial Flow")
    plt.ylabel("Value ($)")

    # pie chart comparison
    all_expenses = {**needs, **wants}
    if all_expenses:
        plt.figure(figsize=(8, 8))
        plt.pie(all_expenses.values(), labels=all_expenses.keys(), autopct='%1.1f%%', shadow=True)
        plt.title("Expense Distribution")

    # retirement prediction
    plt.figure(figsize=(10, 5))
    plt.plot(years, balance_history, marker='o', color='blue', label='Savings Balance')
    plt.axhline(y=retirement_goal, color='red', linestyle='--', label=f'Goal (${target_millions}M)')
    plt.title(f"Pathway to ${target_millions}M")
    plt.xlabel("Years")
    plt.ylabel("Wealth ($)")
    plt.legend()
    plt.grid(True)

    plt.show()

if __name__ == "__main__":
    run_master_financial_simulator()