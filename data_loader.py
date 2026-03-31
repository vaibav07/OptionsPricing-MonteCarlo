import yfinance as yf
import numpy as np

def load_stock_data(ticker, start, end):
    df = yf.download(ticker, start=start, end=end, auto_adjust=True)
    
    closes = df['Close'].squeeze().dropna()
    
    log_returns = np.log(closes / closes.shift(1)).dropna()
    
    mu_daily = log_returns.mean()
    sigma_daily = log_returns.std()
    
    mu = mu_daily * 252
    sigma = sigma_daily * np.sqrt(252)
    
    S0 = float(closes.iloc[-1]) 
    
    return S0, mu, sigma, closes, log_returns