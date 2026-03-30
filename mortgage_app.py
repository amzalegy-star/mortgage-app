import streamlit as st
    "Bank Hapoalim": {"var": 0.031, "fixed": 0.044, "cpi": 0.034, "usd": 0.049},
    "Discount": {"var": 0.033, "fixed": 0.043, "cpi": 0.036, "usd": 0.048},
    "Mizrahi": {"var": 0.030, "fixed": 0.046, "cpi": 0.033, "usd": 0.051},
    "International": {"var": 0.034, "fixed": 0.042, "cpi": 0.037, "usd": 0.047},
}

# ---------------------- SPITZER FUNCTION ----------------------
def calc_payment(principal, annual_rate, months):
    r = annual_rate / 12
    if r == 0:
        return principal / months
    return principal * (r * (1 + r)**months) / ((1 + r)**months - 1)

# ---------------------- RISK-BASED MIX ----------------------
def get_mix(risk):
    if risk == "Low":
        return {"fixed": 0.6, "cpi": 0.3, "var": 0.1, "usd": 0.0}
    elif risk == "Medium":
        return {"fixed": 0.4, "cpi": 0.3, "var": 0.2, "usd": 0.1}
    else:
        return {"fixed": 0.2, "cpi": 0.2, "var": 0.4, "usd": 0.2}

mix = get_mix(risk_level)

# ---------------------- SCENARIO SIMULATION ----------------------
def simulate_scenario(rate, shock=0.0):
    return rate + shock

# ---------------------- MAIN LOOP ----------------------
results_summary = []

for bank, rates in banks.items():
    st.subheader(bank)

    rows = []
    total_payment = 0

    for comp, pct in mix.items():
        principal = loan_amount * pct

        # simulate risk scenarios
        base_rate = rates[comp]
        stressed_rate = simulate_scenario(base_rate, 0.01 if comp in ["var", "usd"] else 0.005)

        payment = calc_payment(principal, base_rate, months)
        stressed_payment = calc_payment(principal, stressed_rate, months)

        total_payment += payment

        rows.append({
            "Component": comp,
            "%": pct,
            "Principal": round(principal, 0),
            "Rate": round(base_rate, 4),
            "Monthly": round(payment, 0),
            "Stress Monthly": round(stressed_payment, 0)
        })

    df = pd.DataFrame(rows)

    st.dataframe(df, use_container_width=True)
    st.metric("Total Monthly", round(total_payment, 0))

    results_summary.append({
        "Bank": bank,
        "Total": total_payment
    })

# ---------------------- COMPARISON ----------------------
st.header("📊 Bank Comparison")
summary_df = pd.DataFrame(results_summary).sort_values(by="Total")
st.dataframe(summary_df, use_container_width=True)

best_bank = summary_df.iloc[0]
st.success(f"🏆 Best Option: {best_bank['Bank']} with {round(best_bank['Total'],0)} ₪/month")

# ---------------------- INSIGHTS ----------------------
st.header("🧠 Insights")
if risk_level == "Low":
    st.write("You chose low risk → more fixed rate, higher stability, higher cost")
elif risk_level == "Medium":
    st.write("Balanced strategy between cost and risk")
else:
    st.write("High risk → lower initial payment but exposed to rate changes")

st.info("Next step: connect real bank APIs + inflation & FX models")
