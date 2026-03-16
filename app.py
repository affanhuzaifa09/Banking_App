import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SBI Smart Banking",
    page_icon="🏦",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #eef2f3, #dfe9f3);
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #0d47a1;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #444;
        margin-bottom: 30px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
    }
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 12px;
        border-radius: 10px;
        margin-top: 10px;
    }
    .info-box {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 12px;
        border-radius: 10px;
        margin-top: 10px;
    }
    .warning-box {
        background-color: #fff3cd;
        color: #856404;
        padding: 12px;
        border-radius: 10px;
        margin-top: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- BANK CLASS ----------------
class BankApplication:
    bank_name = "SBI"

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance
        self.transactions = []

    def add_transaction(self, action, amount=0):
        self.transactions.append({
            "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "action": action,
            "amount": amount,
            "balance": self.balance
        })

    def withdraw(self, amount):
        if amount <= 0:
            return "Enter a valid withdrawal amount"
        if amount > self.balance:
            return "Insufficient Balance"
        self.balance -= amount
        self.add_transaction("Withdraw", amount)
        return f"Transaction Successful. Collected ₹{amount:.2f}"

    def deposit(self, amount):
        if amount <= 0:
            return "Enter a valid deposit amount"
        self.balance += amount
        self.add_transaction("Deposit", amount)
        return f"Deposit Successful. Total Balance: ₹{self.balance:.2f}"

    def update_mobile(self, new_number):
        if len(new_number) != 10 or not new_number.isdigit():
            return "Enter a valid 10-digit mobile number"
        self.mobile_number = new_number
        self.add_transaction("Mobile Updated")
        return f"Mobile number updated successfully: {self.mobile_number}"

    def check_balance(self):
        return f"Total Account Balance: ₹{self.balance:.2f}"


# ---------------- SESSION STATE ----------------
if "account" not in st.session_state:
    st.session_state.account = None

# ---------------- HEADER ----------------
st.markdown('<div class="title">🏦 SBI Smart Banking Application</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">A modern Streamlit banking web app with professional design</div>', unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
menu = ["Create Account", "Deposit", "Withdraw", "Update Mobile", "Check Balance", "Transaction History"]
choice = st.sidebar.selectbox("📌 Select Option", menu)

st.sidebar.markdown("## 🏛 Bank Details")
st.sidebar.info("Welcome to SBI Smart Banking Portal")

if st.session_state.account:
    acc = st.session_state.account
    st.sidebar.markdown("### 👤 Account Holder")
    st.sidebar.write(f"**Name:** {acc.name}")
    st.sidebar.write(f"**A/C No:** {acc.account_number}")
    st.sidebar.write(f"**Mobile:** {acc.mobile_number}")
    st.sidebar.write(f"**Balance:** ₹{acc.balance:.2f}")

# ---------------- CREATE ACCOUNT ----------------
if choice == "Create Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🆕 Create New Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Enter Full Name")
        account_number = st.text_input("Enter Account Number")
        age = st.number_input("Enter Age", min_value=18, step=1)

    with col2:
        mobile = st.text_input("Enter Mobile Number")
        balance = st.number_input("Enter Initial Balance", min_value=0.0, step=100.0)

    if st.button("Create Account", use_container_width=True):
        if name and account_number and mobile:
            if len(mobile) == 10 and mobile.isdigit():
                st.session_state.account = BankApplication(name, account_number, age, mobile, balance)
                st.session_state.account.add_transaction("Account Created", balance)
                st.success("✅ Account Created Successfully!")
            else:
                st.error("❌ Mobile number must be exactly 10 digits")
        else:
            st.error("❌ Please fill all fields")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DEPOSIT ----------------
elif choice == "Deposit":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💰 Deposit Money")

    if st.session_state.account:
        amount = st.number_input("Enter Deposit Amount", min_value=0.0, step=100.0)
        if st.button("Deposit Now", use_container_width=True):
            result = st.session_state.account.deposit(amount)
            if "Successful" in result:
                st.success(result)
            else:
                st.error(result)
    else:
        st.warning("⚠ Create an account first")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- WITHDRAW ----------------
elif choice == "Withdraw":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🏧 Withdraw Money")

    if st.session_state.account:
        amount = st.number_input("Enter Withdrawal Amount", min_value=0.0, step=100.0)
        if st.button("Withdraw Now", use_container_width=True):
            result = st.session_state.account.withdraw(amount)
            if "Successful" in result:
                st.success(result)
            else:
                st.error(result)
    else:
        st.warning("⚠ Create an account first")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- UPDATE MOBILE ----------------
elif choice == "Update Mobile":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📱 Update Mobile Number")

    if st.session_state.account:
        new_mobile = st.text_input("Enter New 10-digit Mobile Number")
        if st.button("Update Mobile", use_container_width=True):
            result = st.session_state.account.update_mobile(new_mobile)
            if "successfully" in result.lower():
                st.success(result)
            else:
                st.error(result)
    else:
        st.warning("⚠ Create an account first")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- CHECK BALANCE ----------------
elif choice == "Check Balance":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Account Balance")

    if st.session_state.account:
        result = st.session_state.account.check_balance()
        st.info(result)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Current Balance", f"₹{st.session_state.account.balance:.2f}")
        with col2:
            st.metric("Bank Name", st.session_state.account.bank_name)
        with col3:
            st.metric("Transactions", len(st.session_state.account.transactions))
    else:
        st.warning("⚠ Create an account first")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- TRANSACTION HISTORY ----------------
elif choice == "Transaction History":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📜 Transaction History")

    if st.session_state.account:
        transactions = st.session_state.account.transactions
        if transactions:
            for txn in reversed(transactions):
                st.write(
                    f"**{txn['time']}** | {txn['action']} | "
                    f"Amount: ₹{txn['amount']:.2f} | Balance: ₹{txn['balance']:.2f}"
                )
        else:
            st.info("No transactions yet")
    else:
        st.warning("⚠ Create an account first")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Developed with ❤️ using Streamlit | SBI Smart Banking Demo")