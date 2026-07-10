import numpy as np
from scipy.stats import norm
import math 

def compute_d1_d2(S,K,T,r,q,sigma):
    d1 = (math.log(S/K) + (r - q + (sigma ** 2 /2)) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return d1, d2


def call_price(S,K,T,r,q,sigma):
    d1, d2 = compute_d1_d2(S,K,T,r,q,sigma)
    call_price = S * math.exp(-q * T) * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
    return call_price

def put_price(S,K,T,r,q,sigma):
    d1, d2 = compute_d1_d2(S,K,T,r,q,sigma)
    put_price = K * math.exp(-r * T) * norm.cdf(-d2) - S * math.exp(-q * T) * norm.cdf(-d1)
    return put_price

def delta(S,K,T,r,q,sigma, option_type: str):
    d1, d2 = compute_d1_d2(S,K,T,r,q,sigma)
    if option_type == 'call':
        return math.exp(-q * T) * norm.cdf(d1)
    elif option_type == 'put':
        return math.exp(-q * T) * (norm.cdf(d1) - 1)

def gamma(S,K,T,r,q,sigma):
    d1, d2 = compute_d1_d2(S,K,T,r,q, sigma)
    return (math.exp(-q * T) * norm.pdf(d1)) / (S * sigma * math.sqrt(T))

def vega(S,K,T,r,q,sigma):
    d1, d2 = compute_d1_d2(S,K,T,r,q, sigma)
    return S * math.exp(-q * T) * norm.pdf(d1) * math.sqrt(T)

def theta(S,K,T,r,q,sigma,option_type):
    d1, d2 = compute_d1_d2(S,K,T,r,q,sigma)
    common = (-S * math.exp(-q * T) * norm.pdf(d1) * sigma) / (2 * math.sqrt(T))
    if option_type == 'call':
        return (common - r * K * math.exp(-r * T) * norm.cdf(d2) + q * S * math.exp(-q * T) * norm.cdf(d1)) / 365
    if option_type == 'put':
        return (common + r * K * math.exp(-r * T) * norm.cdf(-d2) - q * S * math.exp(-q * T) * norm.cdf(-d1)) / 365
    
def rho(S,K,T,r,q,sigma,option_type):
    d1, d2 = compute_d1_d2(S,K,T,r,q, sigma)
    if option_type == 'call':
        return K * T * math.exp(-r * T) * norm.cdf(d2)
    if option_type == 'put':
        return K * T * math.exp(-r * T) * norm.cdf(-d2)