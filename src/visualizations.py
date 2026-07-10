import matplotlib.pyplot as plt
import numpy as np
from src.black_scholes import call_price, put_price, delta, gamma, vega, theta
from src.monte_carlo import convergence_data
from src.monte_carlo import monte_carlo_price


def plot_option_price_vs_stock():
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    S_range = np.linspace(60, 140, 200)
    call_prices = [call_price(S,K,T,r,q,sigma) for S in S_range]
    put_prices = [put_price(S,K,T,r,q,sigma) for S in S_range]
    plt.plot(S_range, call_prices, label = 'Call')
    plt.plot(S_range, put_prices, label = 'Put')
    plt.xlabel('Stock Price')
    plt.ylabel('Option Price')
    plt.legend()
    plt.show()

def plot_delta_vs_stock():
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    S_range = np.linspace(60, 140, 200)
    call_deltas = [delta(S,K,T,r,q,sigma,'call') for S in S_range]
    put_deltas = [delta(S,K,T,r,q,sigma,'put') for S in S_range]
    plt.plot(S_range, call_deltas, label = 'Call')
    plt.plot(S_range, put_deltas, label = 'Put')
    plt.xlabel('Stock Price')
    plt.ylabel('Delta')
    plt.legend()
    plt.show()

def plot_gamma_vs_stock():
    K = 100
    r = 0.05
    q = 0
    sigma = 0.2
    S_range = np.linspace(60, 140, 200)
    T_range = [0.25, 0.5, 1]
    gamma_025 = [gamma(S,K,T_range[0],r,q,sigma) for S in S_range]
    gamma_05 = [gamma(S,K,T_range[1],r,q,sigma) for S in S_range]
    gamma_1 = [gamma(S,K,T_range[2],r,q,sigma) for S in S_range]
    plt.plot(S_range, gamma_025, label = 'T = 0.25')
    plt.plot(S_range, gamma_05, label = 'T = 0.5')
    plt.plot(S_range, gamma_1, label = 'T = 1')
    plt.xlabel('Stock Price')
    plt.ylabel('Gamma')
    plt.legend()
    plt.show()

def plot_vega_vs_stock():
    K = 100
    r = 0.05
    q = 0
    sigma = 0.2
    S_range = np.linspace(60, 140, 200)
    T_range = [0.25, 0.5, 1]
    vega_025 = [vega(S,K,T_range[0],r,q,sigma) for S in S_range]
    vega_05 = [vega(S,K,T_range[1],r,q,sigma) for S in S_range]
    vega_1 = [vega(S,K,T_range[2],r,q,sigma) for S in S_range]
    plt.plot(S_range, vega_025, label = 'T = 0.25')
    plt.plot(S_range, vega_05, label = 'T = 0.5')
    plt.plot(S_range, vega_1, label = 'T = 1')
    plt.xlabel('Stock Price')
    plt.ylabel('Vega')
    plt.legend()
    plt.show()

def plot_theta_vs_time():
    S = 100
    K = 100
    r = 0.05
    q = 0
    sigma = 0.2
    T_range = np.linspace(2, 0.01, 200)
    call_theta = [theta(S,K,T,r,q,sigma, 'call') for T in T_range]
    plt.plot(T_range, call_theta, label = 'Theta')
    plt.xlabel('Time to Expiration (Years)')
    plt.ylabel('Theta (Daily)')
    plt.legend()
    plt.show()

def plot_monte_carlo_convergence():
    S = 100
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    option_type = 'call'
    path_counts = [100, 500, 1000, 5000, 10000, 50000, 100000]
    prices = convergence_data(S,K,T,r,q,sigma, option_type, path_counts)
    bs_price = call_price(S,K,T,r,q,sigma)
    plt.plot(path_counts, prices, label = 'Monte Carlo')
    plt.axhline(bs_price, color = 'red', linestyle = '--', label = 'Black-Scholes')
    plt.xscale('log')
    plt.xlabel('Path Counts')
    plt.ylabel('Prices')
    plt.legend()
    plt.show()
