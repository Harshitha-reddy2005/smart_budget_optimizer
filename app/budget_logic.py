def calculate_summary(income, expenses):
    total_expense = sum(expenses.values())
    balance = income - total_expense
    return total_expense, balance

def get_saving_tips(income, total_expense):
    tips = []
    if income == 0:
        return ["Add your income to calculate savings tips."]

    ratio = total_expense / income
    if ratio >= 0.9:
        tips.append("⚠️ You're spending more than 90% of your income. Cut non-essential costs.")
    elif ratio >= 0.7:
        tips.append("🧮 Try to keep expenses below 70% of your income to save more.")
    else:
        tips.append("✅ Good job! You're maintaining a healthy spending ratio.")

    tips.append("💡 Tip: Apply the 50/30/20 rule — 50% Needs, 30% Wants, 20% Savings.")
    return tips