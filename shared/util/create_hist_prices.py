"""Create historical price data for S&P 500 stocks."""
import yfinance as yf
import pandas as pd
import requests
from io import StringIO


def create_hist_prices(start_date='2000-01-01', end_date='2024-05-01'):
    """Download historical prices for S&P 500 stocks.
    
    Args:
        start_date: Start date for historical data (default: '2000-01-01')
        end_date: End date for historical data (default: '2024-05-01')
    
    Returns:
        DataFrame with historical adjusted close prices for S&P 500 stocks
    """
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get('https://en.wikipedia.org/wiki/List_of_S%26P_500_companies', headers=headers)
    # Define the list of tickers
    tables = pd.read_html(StringIO(response.text))
    # Find the table with ticker symbols (search for table with 'Symbol' column)
    df = None
    symbol_col = None
    for table in tables:
        for col in table.columns:
            col_str = str(col)
            if 'symbol' in col_str.lower() or col_str == 'Symbol':
                df = table
                symbol_col = col
                break
        if df is not None:
            break
    
    if df is None or symbol_col is None:
        raise ValueError("Could not find S&P 500 ticker symbols table on Wikipedia")
    
    sp500_tickers = df[symbol_col].astype(str).tolist()
    
    # Filter out Class B shares that have a '.B' in the ticker name
    sp500_tickers = [ticker for ticker in sp500_tickers if '.B' not in ticker]
    
    # Download historical prices for the list of tickers
    historical_prices = yf.download(sp500_tickers, start=start_date, end=end_date, auto_adjust=False)
    
    # Filter and keep only columns where the first level of the MultiIndex is 'Adj Close'
    historical_prices = historical_prices.loc[:, historical_prices.columns.get_level_values(0) == 'Adj Close']
    
    # Remove the MultiIndex and keep only the second level
    historical_prices.columns = historical_prices.columns.droplevel(0)
    
    MIN_REQUIRED_NUM_OBS_PER_TICKER = 100
    
    # Count non-missing values for each ticker
    ticker_counts = historical_prices.count()
    
    # Filter out tickers with fewer than n=MIN_REQUIRED_NUM_OBS_PER_TICKER=100 non-missing values
    valid_tickers_mask = ticker_counts[ticker_counts >= MIN_REQUIRED_NUM_OBS_PER_TICKER].index
    
    # Filter the DataFrame based on valid tickers
    historical_prices = historical_prices[valid_tickers_mask]

    return historical_prices

