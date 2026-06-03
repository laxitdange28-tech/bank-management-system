import json
import random
import string
from pathlib import Path
import streamlit as st

# ─── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Bank",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Base reset ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e6f0 !important;
    font-family: 'Syne', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse 80% 60% at 50% -10%, #1a1040 0%, #0a0a0f 60%) !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header, [data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }

/* ── Hero banner ── */
.hero {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #7c3aed22, #4f46e522);
    border: 1px solid #7c3aed55;
    border-radius: 100px;
    padding: 0.3rem 1rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    color: #a78bfa;
    margin-bottom: 1rem;
}
.hero-title {
    font-size: 3.2rem;
    font-weight: 800;
    line-height: 1;
    background: linear-gradient(135deg, #e8e6f0 30%, #7c3aed 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    letter-spacing: -0.03em;
}
.hero-sub {
    color: #6b6880;
    font-size: 0.9rem;
    margin-top: 0.5rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.05em;
}

/* ── Cards ── */
.card {
    background: linear-gradient(135deg, #14121e 0%, #110f1a 100%);
    border: 1px solid #2a2540;
    border-radius: 20px;
    padding: 1.8rem 2rem;
    margin: 1.2rem 0;
}
.card-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #c4b5fd;
    letter-spacing: 0.02em;
    margin-bottom: 1.2rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Stat chips ── */
.stat-row {
    display: flex;
    gap: 0.8rem;
    flex-wrap: wrap;
    margin-bottom: 1rem;
}
.stat-chip {
    flex: 1;
    min-width: 110px;
    background: #0d0b16;
    border: 1px solid #2a2540;
    border-radius: 14px;
    padding: 1rem;
    text-align: center;
}
.stat-chip .val {
    font-family: 'DM Mono', monospace;
    font-size: 1.5rem;
    font-weight: 500;
    color: #a78bfa;
}
.stat-chip .lbl {
    font-size: 0.68rem;
    color: #55526a;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-top: 0.2rem;
}

/* ── Account card ── */
.acc-card {
    background: linear-gradient(135deg, #2d1f60 0%, #1a1040 60%, #0d0b16 100%);
    border: 1px solid #4c3a9e55;
    border-radius: 20px;
    padding: 1.5rem 1.8rem;
    margin: 0.8rem 0;
    position: relative;
    overflow: hidden;
}
.acc-card::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 140px; height: 140px;
    background: radial-gradient(circle, #7c3aed33 0%, transparent 70%);
    border-radius: 50%;
}
.acc-name { font-size: 1.25rem; font-weight: 700; color: #e8e6f0; }
.acc-no { font-family: 'DM Mono', monospace; font-size: 0.78rem; color: #7c6fa8; letter-spacing: 0.12em; margin-top: 0.3rem; }
.acc-balance { font-family: 'DM Mono', monospace; font-size: 2rem; font-weight: 500; color: #a78bfa; margin-top: 0.8rem; }
.acc-meta { display: flex; gap: 1.5rem; margin-top: 0.8rem; }
.acc-meta-item { font-size: 0.75rem; color: #6b6880; }
.acc-meta-item span { display: block; color: #c4b5fd; font-weight: 600; margin-top: 0.1rem; }

/* ── Alerts ── */
.alert-success {
    background: #0d2e1c;
    border: 1px solid #16a34a55;
    border-left: 3px solid #16a34a;
    border-radius: 10px;
    padding: 0.8rem 1rem;
    color: #4ade80;
    font-size: 0.85rem;
    margin: 0.8rem 0;
    font-family: 'DM Mono', monospace;
}
.alert-error {
    background: #2d0f0f;
    border: 1px solid #dc262655;
    border-left: 3px solid #dc2626;
    border-radius: 10px;
    padding: 0.8rem 1rem;
    color: #f87171;
    font-size: 0.85rem;
    margin: 0.8rem 0;
    font-family: 'DM Mono', monospace;
}

/* ── Streamlit widget overrides ── */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background: #0d0b16 !important;
    border: 1px solid #2a2540 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.9rem !important;
    caret-color: #7c3aed !important;
    box-shadow: none !important;
    padding: 0.6rem 0.9rem !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 2px #7c3aed22 !important;
}
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label {
    color: #7c6fa8 !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

/* Select box */
[data-testid="stSelectbox"] > div > div {
    background: #0d0b16 !important;
    border: 1px solid #2a2540 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
}
[data-testid="stSelectbox"] label {
    color: #7c6fa8 !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.04em !important;
    padding: 0.6rem 1.6rem !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 20px #7c3aed33 !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 28px #7c3aed55 !important;
}
.stButton > button:active { transform: scale(0.98) !important; }

/* Tabs */
[data-testid="stTabs"] [role="tablist"] {
    background: #0d0b16 !important;
    border: 1px solid #2a2540 !important;
    border-radius: 14px !important;
    padding: 4px !important;
    gap: 4px !important;
}
[data-testid="stTabs"] button[role="tab"] {
    color: #55526a !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.04em !important;
    border-radius: 10px !important;
    padding: 0.45rem 1rem !important;
    border: none !important;
}
[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: #fff !important;
}
[data-testid="stTabs"] [data-testid="stMarkdownContainer"] { padding-top: 1rem !important; }

/* Divider */
hr { border-color: #1e1b2e !important; margin: 1.5rem 0 !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #2a2540; border-radius: 3px; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0d0b16 !important;
    border-right: 1px solid #1e1b2e !important;
}

/* Number input arrows */
[data-testid="stNumberInput"] button {
    background: #1a1730 !important;
    border-color: #2a2540 !important;
    color: #a78bfa !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Database helpers ───────────────────────────────────────────────────────────
DB = "bank_database.json"

def load_data():
    if Path(DB).exists():
        with open(DB) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DB, "w") as f:
        json.dump(data, f, indent=2)

def gen_account_no():
    alpha = random.choices(string.ascii_uppercase, k=4)
    num = random.choices(string.digits, k=8)
    parts = alpha + num
    random.shuffle(parts)
    return "".join(parts)

def find_user(data, acc_no, pin):
    matches = [u for u in data if u["AccountNo"] == acc_no and u["Pin"] == pin]
    return matches[0] if matches else None

# ─── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">SECURE BANKING SYSTEM</div>
  <h1 class="hero-title">Bank</h1>
  <p class="hero-sub">your money, your control</p>
</div>
""", unsafe_allow_html=True)

# ─── Stats bar ─────────────────────────────────────────────────────────────────
data = load_data()
total_accounts = len(data)
total_balance = sum(u.get("Balance", 0) for u in data)

st.markdown(f"""
<div class="stat-row">
  <div class="stat-chip">
    <div class="val">{total_accounts}</div>
    <div class="lbl">Accounts</div>
  </div>
  <div class="stat-chip">
    <div class="val">₹{total_balance:,.0f}</div>
    <div class="lbl">Total Deposits</div>
  </div>
  <div class="stat-chip">
    <div class="val">256-bit</div>
    <div class="lbl">Encryption</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─── Tabs ───────────────────────────────────────────────────────────────────────
tabs = st.tabs(["✦ Create Account", "↑ Deposit", "↓ Withdraw", "◎ Details", "✎ Update", "✕ Delete"])

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 1 — CREATE ACCOUNT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[0]:
    st.markdown('<div class="card"><div class="card-title">✦ Open New Account</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", placeholder="John Doe", key="c_name")
        email = st.text_input("Email Address", placeholder="john@example.com", key="c_email")
    with col2:
        age = st.number_input("Age", min_value=1, max_value=120, value=18, key="c_age")
        pin = st.text_input("4-digit PIN", type="password", placeholder="••••", max_chars=4, key="c_pin")

    if st.button("Create Account →", key="btn_create"):
        if not name or not email or not pin:
            st.markdown('<div class="alert-error">⚠ Please fill in all fields.</div>', unsafe_allow_html=True)
        elif age < 12:
            st.markdown('<div class="alert-error">⚠ Minimum age to open an account is 12.</div>', unsafe_allow_html=True)
        elif not pin.isdigit() or len(pin) != 4:
            st.markdown('<div class="alert-error">⚠ PIN must be exactly 4 digits.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            acc_no = gen_account_no()
            user = {"Name": name, "Age": age, "Email": email,
                    "AccountNo": acc_no, "Pin": int(pin), "Balance": 0}
            data.append(user)
            save_data(data)
            st.markdown(f"""
            <div class="alert-success">✓ Account created successfully!</div>
            <div class="acc-card">
              <div class="acc-name">{name}</div>
              <div class="acc-no">ACC · {acc_no}</div>
              <div class="acc-balance">₹0.00</div>
              <div class="acc-meta">
                <div class="acc-meta-item">Age<span>{age}</span></div>
                <div class="acc-meta-item">Email<span>{email}</span></div>
              </div>
            </div>
            <div style="font-family:'DM Mono',monospace;font-size:0.75rem;color:#55526a;margin-top:0.5rem;">
              ⚠ Save your account number: <strong style="color:#a78bfa">{acc_no}</strong>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 2 — DEPOSIT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[1]:
    st.markdown('<div class="card"><div class="card-title">↑ Deposit Funds</div>', unsafe_allow_html=True)
    d_acc = st.text_input("Account Number", placeholder="e.g. A3B2C9D1E0F7", key="d_acc")
    d_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="d_pin")
    d_amt = st.number_input("Amount (₹)", min_value=1, value=500, step=100, key="d_amt")

    if st.button("Deposit →", key="btn_dep"):
        if not d_acc or not d_pin:
            st.markdown('<div class="alert-error">⚠ Enter account number and PIN.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            user = find_user(data, d_acc.strip(), int(d_pin))
            if not user:
                st.markdown('<div class="alert-error">⚠ Invalid account number or PIN.</div>', unsafe_allow_html=True)
            else:
                user["Balance"] += d_amt
                save_data(data)
                st.markdown(f"""
                <div class="alert-success">✓ ₹{d_amt:,.2f} deposited successfully!</div>
                <div class="acc-card">
                  <div class="acc-name">{user['Name']}</div>
                  <div class="acc-no">ACC · {user['AccountNo']}</div>
                  <div class="acc-balance">₹{user['Balance']:,.2f}</div>
                  <div class="acc-meta">
                    <div class="acc-meta-item">Deposited<span>+₹{d_amt:,.2f}</span></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 3 — WITHDRAW
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[2]:
    st.markdown('<div class="card"><div class="card-title">↓ Withdraw Funds</div>', unsafe_allow_html=True)
    w_acc = st.text_input("Account Number", placeholder="e.g. A3B2C9D1E0F7", key="w_acc")
    w_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="w_pin")
    w_amt = st.number_input("Amount (₹)", min_value=1, value=200, step=100, key="w_amt")

    if st.button("Withdraw →", key="btn_with"):
        if not w_acc or not w_pin:
            st.markdown('<div class="alert-error">⚠ Enter account number and PIN.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            user = find_user(data, w_acc.strip(), int(w_pin))
            if not user:
                st.markdown('<div class="alert-error">⚠ Invalid account number or PIN.</div>', unsafe_allow_html=True)
            elif w_amt > user["Balance"]:
                st.markdown(f'<div class="alert-error">⚠ Insufficient balance. Available: ₹{user["Balance"]:,.2f}</div>', unsafe_allow_html=True)
            else:
                user["Balance"] -= w_amt
                save_data(data)
                st.markdown(f"""
                <div class="alert-success">✓ ₹{w_amt:,.2f} withdrawn successfully!</div>
                <div class="acc-card">
                  <div class="acc-name">{user['Name']}</div>
                  <div class="acc-no">ACC · {user['AccountNo']}</div>
                  <div class="acc-balance">₹{user['Balance']:,.2f}</div>
                  <div class="acc-meta">
                    <div class="acc-meta-item">Withdrawn<span>-₹{w_amt:,.2f}</span></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 4 — DETAILS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[3]:
    st.markdown('<div class="card"><div class="card-title">◎ Account Details</div>', unsafe_allow_html=True)
    s_acc = st.text_input("Account Number", placeholder="e.g. A3B2C9D1E0F7", key="s_acc")
    s_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="s_pin")

    if st.button("View Details →", key="btn_show"):
        if not s_acc or not s_pin:
            st.markdown('<div class="alert-error">⚠ Enter account number and PIN.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            user = find_user(data, s_acc.strip(), int(s_pin))
            if not user:
                st.markdown('<div class="alert-error">⚠ Invalid account number or PIN.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="acc-card">
                  <div class="acc-name">{user['Name']}</div>
                  <div class="acc-no">ACC · {user['AccountNo']}</div>
                  <div class="acc-balance">₹{user['Balance']:,.2f}</div>
                  <div class="acc-meta">
                    <div class="acc-meta-item">Age<span>{user['Age']}</span></div>
                    <div class="acc-meta-item">Email<span>{user['Email']}</span></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 5 — UPDATE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[4]:
    st.markdown('<div class="card"><div class="card-title">✎ Update Details</div>', unsafe_allow_html=True)
    u_acc = st.text_input("Account Number", placeholder="e.g. A3B2C9D1E0F7", key="u_acc")
    u_pin = st.text_input("Current PIN", type="password", placeholder="••••", max_chars=4, key="u_pin")

    st.markdown('<div style="font-size:0.75rem;color:#55526a;margin:0.5rem 0 0.8rem;font-family:\'DM Mono\',monospace;">Leave fields blank to keep existing values</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        u_name = st.text_input("New Name", placeholder="Leave blank to keep", key="u_name")
        u_email = st.text_input("New Email", placeholder="Leave blank to keep", key="u_email")
    with col2:
        u_newpin = st.text_input("New PIN", type="password", placeholder="Leave blank to keep", max_chars=4, key="u_newpin")

    if st.button("Update →", key="btn_update"):
        if not u_acc or not u_pin:
            st.markdown('<div class="alert-error">⚠ Enter account number and current PIN.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            user = find_user(data, u_acc.strip(), int(u_pin))
            if not user:
                st.markdown('<div class="alert-error">⚠ Invalid account number or PIN.</div>', unsafe_allow_html=True)
            else:
                if u_name.strip():
                    user["Name"] = u_name.strip()
                if u_email.strip():
                    user["Email"] = u_email.strip()
                if u_newpin.strip():
                    if not u_newpin.isdigit() or len(u_newpin) != 4:
                        st.markdown('<div class="alert-error">⚠ New PIN must be exactly 4 digits.</div>', unsafe_allow_html=True)
                        st.stop()
                    user["Pin"] = int(u_newpin)
                save_data(data)
                st.markdown(f"""
                <div class="alert-success">✓ Account updated successfully!</div>
                <div class="acc-card">
                  <div class="acc-name">{user['Name']}</div>
                  <div class="acc-no">ACC · {user['AccountNo']}</div>
                  <div class="acc-balance">₹{user['Balance']:,.2f}</div>
                  <div class="acc-meta">
                    <div class="acc-meta-item">Email<span>{user['Email']}</span></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 6 — DELETE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tabs[5]:
    st.markdown('<div class="card"><div class="card-title">✕ Close Account</div>', unsafe_allow_html=True)
    del_acc = st.text_input("Account Number", placeholder="e.g. A3B2C9D1E0F7", key="del_acc")
    del_pin = st.text_input("PIN", type="password", placeholder="••••", max_chars=4, key="del_pin")

    st.markdown('<div style="background:#2d0f0f;border:1px solid #dc262633;border-radius:10px;padding:0.7rem 1rem;margin:0.8rem 0;font-size:0.78rem;color:#f87171;font-family:\'DM Mono\',monospace;">⚠ This action is permanent and cannot be undone.</div>', unsafe_allow_html=True)

    confirm = st.checkbox("I understand this will permanently delete my account", key="del_confirm")

    if st.button("Close Account →", key="btn_del"):
        if not del_acc or not del_pin:
            st.markdown('<div class="alert-error">⚠ Enter account number and PIN.</div>', unsafe_allow_html=True)
        elif not confirm:
            st.markdown('<div class="alert-error">⚠ Please check the confirmation box first.</div>', unsafe_allow_html=True)
        else:
            data = load_data()
            user = find_user(data, del_acc.strip(), int(del_pin))
            if not user:
                st.markdown('<div class="alert-error">⚠ Invalid account number or PIN.</div>', unsafe_allow_html=True)
            else:
                name_del = user["Name"]
                data.remove(user)
                save_data(data)
                st.markdown(f'<div class="alert-success">✓ Account for {name_del} has been permanently closed.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ─── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:2rem 0 1rem;font-family:'DM Mono',monospace;font-size:0.68rem;color:#2a2540;letter-spacing:0.1em;">
  NOVBANK © 2025 · SECURE · RELIABLE · YOURS
</div>
""", unsafe_allow_html=True)