
import streamlit as st

st.set_page_config(page_title="Smart Expense Splitter", layout="centered")

st.title("💸 Smart Expense Splitter")
st.write("Split group expenses easily and know who owes whom.")

num_people = st.number_input("Number of people", min_value=2, step=1)

people = []
expenses = {}

if num_people:
    st.subheader("Enter Names")
    for i in range(num_people):
        name = st.text_input(f"Person {i+1} name")
        if name:
            people.append(name)
            expenses[name] = 0

if people:
    st.subheader("Enter Expenses")
    for person in people:
        amount = st.number_input(f"Amount paid by {person}", min_value=0.0, step=10.0)
        expenses[person] = amount

    if st.button("Calculate Split"):
        total_expense = sum(expenses.values())
        share = total_expense / len(people)

        st.subheader("📊 Expense Summary")
        st.write(f"**Total Expense:** ₹{total_expense}")
        st.write(f"**Each Person Should Pay:** ₹{share:.2f}")

        balances = {p: expenses[p] - share for p in people}

        st.subheader("💰 Balances")
        for person, balance in balances.items():
            if balance > 0:
                st.success(f"{person} gets back ₹{balance:.2f}")
            elif balance < 0:
                st.error(f"{person} owes ₹{-balance:.2f}")
            else:
                st.info(f"{person} is settled")

        st.subheader("🔁 Who Pays Whom")
        debtors = {p: -b for p, b in balances.items() if b < 0}
        creditors = {p: b for p, b in balances.items() if b > 0}

        for debtor, debt in debtors.items():
            for creditor, credit in creditors.items():
                if debt > 0 and credit > 0:
                    pay = min(debt, credit)
                    st.write(f"👉 {debtor} pays ₹{pay:.2f} to {creditor}")
                    debtors[debtor] -= pay
                    creditors[creditor] -= pay
