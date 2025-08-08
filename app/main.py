import streamlit as st
from app.budget_logic import calculate_summary, get_saving_tips
from app.visualizations import show_pie_chart, show_bar_chart

st.set_page_config(page_title="Smart Budget Optimizer", layout="centered")
st.title("💸 Smart Budget Optimizer for Students")
st.markdown("Predict your expenses, visualize them, and get smart savings tips!")

# --- Input Section ---
st.markdown("---")
st.header("1. Monthly Budget Input")
income = st.number_input("Monthly Income (in ₹)", min_value=0, step=100)

categories = ['Rent', 'Food', 'Transport', 'Entertainment', 'Utilities', 'Others']
expenses = {}

for category in categories:
    expenses[category] = st.number_input(f"{category} (in ₹)", min_value=0, step=50)

# --- Summary ---
st.markdown("---")
st.header("2. Summary")
total_expense, balance = calculate_summary(income, expenses)

col1, col2 = st.columns(2)
col1.metric("Total Expenses", f"₹{total_expense}")
col2.metric("Remaining Balance", f"₹{balance}", delta=f"{balance - income:.0f}")

# --- Visualizations ---
st.markdown("---")
st.header("3. Expense Breakdown")

if any(value > 0 for value in expenses.values()):
    col1, col2 = st.columns(2)
    with col1:
        show_pie_chart(expenses)
    with col2:
        show_bar_chart(expenses)
else:
    st.info("Enter some expenses above to see the charts.")

# --- Tips ---
if income > 0:
    st.markdown("---")
    st.header("4. Savings Strategy & Tips")
    for tip in get_saving_tips(income, total_expense):
        st.markdown(f"- {tip}")

st.markdown("---")
st.caption("Made for students who want to manage their money smartly! 💰")


