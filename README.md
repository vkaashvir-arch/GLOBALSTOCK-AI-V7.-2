# GLOBALSTOCK-AI-V7.-2
# GLOBALSTOCK AI V7

Educational stock-market research dashboard.

## Run locally

Install dependencies:

    pip install -r requirements.txt

Start the dashboard:

    streamlit run app.py

## Current capabilities

- Historical market data retrieval through Yahoo Finance
- Historical closing-price chart
- Basic market-data overview
- Educational research interface

## Current limitations

- The real AI prediction model is not connected.
- Model performance integration is pending.
- Market data may be delayed.
- No brokerage or trade execution functionality exists.

This application is for educational and informational use only.


## Streamlit Community Cloud deployment

1. Place this deployment package in a dedicated GitHub repository.
2. Review the repository contents before making it public.
3. Keep credentials and `.streamlit/secrets.toml` out of Git.
4. In Streamlit Community Cloud, select the repository and branch.
5. Set the application entry point to `app.py`.
6. Deploy only after reviewing the app's limitations and disclaimer.

### Current model status

The dashboard adapter is present, but the real trained model has not
yet been verified and connected. Do not interpret market-data displays
as AI-generated predictions.

### Intended use

This application is for educational and informational purposes.
It is not financial advice and does not execute trades.
