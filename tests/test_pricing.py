from src.black_scholes import call_price, put_price, delta, gamma
from src.finite_difference import fd_delta, fd_gamma
import math

def test_put_call_parity():
    S = 100
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    C = call_price(S,K,T,r,q,sigma)
    P = put_price(S,K,T,r,q,sigma)
    left = C - P
    right = S * math.exp(-q * T) - K * math.exp(-r * T)
    assert abs(left - right) < 0.0001

def test_delta_identity():
    S = 100
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    delta_call = delta(S,K,T,r,q,sigma, 'call')
    delta_put = delta(S,K,T,r,q,sigma, 'put')
    EV = math.exp(-q * T)
    assert abs(delta_call - delta_put - EV) < 0.0001

def test_gamma_call_put_equal():
    S = 100
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    gamma_call = gamma(S,K,T,r,q,sigma)
    gamma_put = gamma(S,K,T,r,q,sigma)
    assert abs(gamma_call - gamma_put) < 0.001

def test_fd_delta_agrees():
    S = 100
    K = 100
    T = 1
    r = 0.05
    q = 0
    sigma = 0.2
    delta_cf = delta(S,K,T,r,q,sigma,'call')
    delta_fd = fd_delta(S,K,T,r,q,sigma,'call')
    assert abs(delta_cf - delta_fd) < 0.0001
    

