# data_collection/fetch_market_data.py
import yfinance as yf

def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    data = stock.history(period='1d')
    return data

if __name__ == "__main__":
    print(get_stock_data('AAPL'))