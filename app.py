

import streamlit as st
import yfinance as yf
import pandas as pd

from globalstock_ai_v7_adapter import PredictionAdapter

st.set_page_config(
    page_title="GLOBALSTOCK AI V7",
    page_icon="📊",
    layout="wide"
)

adapter = PredictionAdapter()

st.title("GLOBALSTOCK AI V7")
st.caption("AI-powered stock research and market analysis dashboard")

st.info(
    "Educational research application. "
    "Market data may be delayed. No trades are executed."
)

st.sidebar.header("Analysis Settings")

symbol = st.sidebar.text_input(
    "Stock Symbol",
    value="RELIANCE.NS"
).strip().upper()

period_options = {
    "1 Month": "1mo",
    "3 Months": "3mo",
    "6 Months": "6mo",
    "1 Year": "1y",
    "2 Years": "2y",
    "5 Years": "5y"
}

selected_period = st.sidebar.selectbox(
    "Analysis Period",
    list(period_options.keys()),
    index=3
)

period = period_options[selected_period]

@st.cache_data(ttl=300)
def fetch_market_data(symbol, period):
    ticker = yf.Ticker(symbol)
    frame = ticker.history(
        period=period,
        interval="1d",
        auto_adjust=True
    )

    if frame is None or frame.empty:
        return pd.DataFrame()

    required = ["Open", "High", "Low", "Close", "Volume"]

    if not all(col in frame.columns for col in required):
        return pd.DataFrame()

    frame = frame[required].copy()
    frame = frame.dropna(subset=["Open", "High", "Low", "Close"])

    return frame

tab1, tab2, tab3, tab4 = st.tabs([
    "Market Overview",
    "AI Analysis",
    "Model Performance",
    "Reports"
])

with tab1:
    st.subheader("Historical Market Overview")

    if st.button("Load Market Data"):
        st.cache_data.clear()

    try:
        market_data = fetch_market_data(symbol, period)

        if market_data.empty:
            st.warning(
                "No market data returned. Check the symbol "
                "or data-provider availability."
            )
        else:
            latest_close = float(market_data["Close"].iloc[-1])

            if len(market_data) >= 2:
                previous_close = float(
                    market_data["Close"].iloc[-2]
                )
                daily_change = (
                    (latest_close - previous_close)
                    / previous_close
                ) * 100
            else:
                daily_change = 0.0

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Latest Available Close",
                f"{latest_close:,.2f}"
            )

            col2.metric(
                "Daily Change",
                f"{daily_change:.2f}%"
            )

            col3.metric(
                "Observations",
                len(market_data)
            )

            st.subheader("Historical Closing Prices")
            st.line_chart(market_data["Close"])

            st.subheader("Historical OHLC Data")
            st.dataframe(
                market_data.tail(20),
                use_container_width=True
            )

            st.caption(
                "Source: Yahoo Finance. "
                "Latest available observation may be delayed."
            )

    except Exception as exc:
        st.error(f"Market data retrieval failed: {exc}")

with tab2:
    st.subheader("AI Analysis")

    st.warning(
        "The real AI prediction model has not yet been connected. "
        "No simulated prediction is presented as a real forecast."
    )

with tab3:
    st.subheader("Model Performance")
    st.info(
        "Verified model evaluation metrics will be integrated "
        "after the inference pipeline is validated."
    )

with tab4:
    st.subheader("Reports")
    st.info(
        "Report generation integration is pending."
    )



# ======================================================================
# GLOBALSTOCK_AI_V7_STEP_50J_MODEL_PANEL
# Dashboard connection to the model adapter
# ======================================================================

import streamlit as st

try:
    from globalstock_ai_v7_adapter import is_model_connected

    st.divider()
    st.subheader("AI Model Connection")

    if is_model_connected():
        st.success("A predictor is registered with the model adapter.")
        st.info(
            "Prediction execution remains subject to the verified "
            "model feature contract and validation."
        )
    else:
        st.warning("Real prediction model is not connected yet.")
        st.caption(
            "Market-data display is available, but AI predictions "
            "are disabled until the real model and preprocessing "
            "pipeline are safely integrated."
        )

except Exception as model_status_error:
    st.error("Model adapter status is unavailable.")
    st.caption(str(model_status_error))
