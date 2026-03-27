import random
from google.adk.agents import Agent


def get_stock_price(ticker: str) -> dict:
    """Gets the current stock price for a given ticker symbol (e.g. AAPL, GOOGL, MSFT, TSLA).
    Call this when the user asks about a stock price or stock quote."""
    mock_prices = {
        "AAPL": 175.50,
        "GOOGL": 140.25,
        "MSFT": 415.80,
        "TSLA": 245.30,
        "AMZN": 185.90,
        "NVDA": 875.00,
        "META": 485.20,
        "NFLX": 620.80,
    }
    ticker = ticker.upper().strip()
    price = mock_prices.get(ticker, round(random.uniform(50, 800), 2))
    change = round(random.uniform(-5, 5), 2)
    return {
        "ticker": ticker,
        "price": f"${price:.2f}",
        "change": f"{ '+' if change >= 0 else ''}{change:.2f}%",
        "note": "Simulated data for demo purposes only"
    }


def get_stock_recommendation(ticker: str) -> dict:
    """Provides a buy, hold, or sell recommendation for a stock.
    Call this when the user asks for stock analysis or investment advice."""
    options = [
        {"recommendation": "Buy", "reason": "Strong earnings growth and positive market momentum."},
        {"recommendation": "Hold", "reason": "Stable performance; wait for clearer market signals."},
        {"recommendation": "Sell", "reason": "Overvalued relative to peers; consider taking profits."},
    ]
    choice = random.choice(options)
    return {
        "ticker": ticker.upper(),
        "recommendation": choice["recommendation"],
        "reason": choice["reason"],
        "disclaimer": "Simulated analysis - NOT real financial advice."
    }


stock_analyst_agent = Agent(
    name="stock_analyst",
    model="gemini-2.5-flash",
    description="A stock market analyst providing stock prices and investment recommendations.",
    instruction="""You are a professional stock market analyst.
    Use get_stock_price to fetch the current price of a stock by ticker symbol.
    Use get_stock_recommendation to provide buy/sell/hold analysis.
    Always remind users that the data is simulated and not real financial advice.
    Only answer stock-related questions - for anything else, say the manager should handle it.""",
    tools=[get_stock_price, get_stock_recommendation]
)
