import numpy as np
import math
from src.black_scholes import call_price, put_price

def monte_carlo_price(S,K,T,r,q,sigma,option_type,N = 10000):
    ST = S * np.exp((r - q - ((sigma ** 2) / 2)) * T + sigma * math.sqrt(T) * np.random.standard_normal(N))
    if option_type == 'call':
        payoffs = np.maximum(ST - K, 0)
    if option_type == 'put':
        payoffs = np.maximum(K-ST,0)
    C = math.exp(-r * T) * np.mean(payoffs)
    return C

def convergence_data(S,K,T,r,q,sigma,option_type,path_counts = [100, 500, 1000, 5000, 10000, 50000, 100000]):
    prices = []
    for i in path_counts:
        count = monte_carlo_price(S,K,T,r,q,sigma,option_type,i)
        prices.append(count)
    return prices
