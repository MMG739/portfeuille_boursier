from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "UO54M70YSQLRBYWM"
BASE_URL = "https://www.alphavantage.co/query"


def call_api(params):
    resp = requests.get(BASE_URL, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    if "Error Message" in data:
        raise ValueError(data["Error Message"])
    return data


def get_stock_overview(ticker_symbol):
    data = call_api({
        "function": "OVERVIEW",
        "symbol": ticker_symbol,
        "apikey": API_KEY
    })
    if not data:
        raise ValueError(f"Aucune donnée OVERVIEW pour {ticker_symbol}")
    return {
        "symbol": data.get("Symbol"),
        "name": data.get("Name"),
        "sector": data.get("Sector"),
        "industry": data.get("Industry"),
        "exchange": data.get("Exchange"),
        "currency": data.get("Currency"),
        "market_cap": data.get("MarketCapitalization"),
        "pe_ratio": data.get("PERatio"),
        "eps": data.get("EPS"),
        "dividend_yield": data.get("DividendYield"),
        "52w_high": data.get("52WeekHigh"),
        "52w_low": data.get("52WeekLow"),
        "description": data.get("Description"),
        "asset_type": data.get("AssetType"),  # Nouveau : pour détecter si c'est un ETF
    }


def get_etf_profile(ticker_symbol):
    data = call_api({
        "function": "ETF_PROFILE",
        "symbol": ticker_symbol,
        "apikey": API_KEY
    })
    profile = {
        "net_assets": data.get("netAssets"),
        "expense_ratio": data.get("expenseRatio"),
        "turnover": data.get("turnover"),
        "inception_date": data.get("inceptionDate"),
        "nav": data.get("nav"),
        "asset_type_allocation": data.get("assetTypeAllocation", []),
        "sector_allocation": data.get("sectorAllocation", []),
    }
    holdings = data.get("holdings", [])
    return profile, (holdings[:10] if isinstance(holdings, list) else [])


@app.route('/', methods=['GET', 'POST'])
def home():
    overview = None
    etf_profile = None
    holdings = []
    error = None
    ticker_symbol = None

    if request.method == 'POST':
        ticker_symbol = request.form.get('ticker', '').strip().upper()
        if ticker_symbol:
            try:
                overview = get_stock_overview(ticker_symbol)
                if overview.get("asset_type") == "ETF":
                    try:
                        etf_profile, holdings = get_etf_profile(ticker_symbol)
                    except Exception:
                        etf_profile, holdings = None, []
            except Exception as e:
                error = f"Erreur lors de la récupération des données : {e}"

    return render_template(
        'index.html',
        ticker_symbol=ticker_symbol,
        overview=overview,
        etf_profile=etf_profile,
        holdings=holdings,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True, port=8000)