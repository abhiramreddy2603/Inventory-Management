import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Inventory Risk Prediction",
    page_icon="📦",
    layout="wide"
)

# Load trained model
model = joblib.load("best_inventory_model.pkl")

# Application title
st.title("📦 Inventory Management System")

st.subheader("Stock Risk Prediction")

st.write(
    "Enter inventory details to predict whether "
    "the product is at risk of stockout or overstock."
)

# Input form
st.header("Enter Inventory Details")

with st.form("inventory_form"):

    col1, col2 = st.columns(2)

    with col1:

        current_stock = st.number_input(
            "Current Stock", min_value=0, value=550
        )

        avg_daily_demand = st.number_input(
            "Average Daily Demand",
            min_value=0.0,
            value=45.0
        )

        lead_time_days = st.number_input(
            "Lead Time Days",
            min_value=0.0,
            value=6.0
        )

        reorder_point = st.number_input(
            "Reorder Point",
            min_value=0.0,
            value=340.0
        )

    with col2:

        sales_last_30_days = st.number_input(
            "Sales Last 30 Days",
            min_value=0.0,
            value=1500.0
        )

        stock_turnover_ratio = st.number_input(
            "Stock Turnover Ratio",
            min_value=0.0,
            value=4.0
        )

        forecast_error = st.number_input(
            "Forecast Error",
            value=-2.0
        )

        season = st.selectbox(
            "Season",
            ["peak", "off-peak"]
        )

        item_category = st.selectbox(
            "Item Category",
            ["essential", "non-essential"]
        )

        supplier_reliability = st.selectbox(
            "Supplier Reliability",
            ["low", "high"]
        )

    submit = st.form_submit_button(
        "Predict Stock Status",
        use_container_width=True
    )


# Prediction
if submit:

    input_data = pd.DataFrame([{

        "current_stock": current_stock,

        "avg_daily_demand": avg_daily_demand,

        "lead_time_days": lead_time_days,

        "reorder_point": reorder_point,

        "sales_last_30_days": sales_last_30_days,

        "stock_turnover_ratio": stock_turnover_ratio,

        "forecast_error": forecast_error,

        "season": season,

        "item_category": item_category,

        "supplier_reliability": supplier_reliability

    }])

    prediction = model.predict(input_data)[0]

    st.divider()

    st.header("Prediction Result")

    if prediction == "stockout":

        st.error("⚠️ STOCKOUT RISK DETECTED")

        st.write(
            "The model predicts a stockout condition. "
            "Review replenishment requirements."
        )

    elif prediction == "overstock":

        st.success("OVERSTOCK CONDITION DETECTED")

        st.write(
            "The model predicts an overstock condition. "
            "Review inventory levels and demand."
        )

    else:

        st.info(f"Predicted Status: {prediction}")

    st.subheader("Input Details")

    st.dataframe(input_data, use_container_width=True)

    # Prediction probability
    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(input_data)[0]

        probability_df = pd.DataFrame({
            "Stock Status": model.classes_,
            "Probability (%)": probabilities * 100
        })

        st.subheader("Prediction Probability")

        st.dataframe(
            probability_df,
            use_container_width=True
        )