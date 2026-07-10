from src.black_scholes import call_price, put_price

def fd_delta(S,K,T,r,q,sigma,option_type,h = 0.01):
    if option_type == 'call':
        price_up = (call_price(S+h,K,T,r,q,sigma) - call_price(S-h,K,T,r,q,sigma)) / (2 * h)
        return price_up
    if option_type == 'put':
        price_up = (put_price(S+h,K,T,r,q,sigma) - put_price(S-h,K,T,r,q,sigma)) / (2 * h)
        return price_up
    
def fd_gamma(S,K,T,r,q,sigma,option_type,h = 0.01):
    if option_type == 'call':
        gamma = (call_price(S+h,K,T,r,q,sigma) - 2 * call_price(S,K,T,r,q,sigma) + call_price(S-h,K,T,r,q,sigma)) / (h ** 2)
        return gamma
    if option_type == 'put':
        gamma = (put_price(S+h,K,T,r,q,sigma) - 2 * put_price(S,K,T,r,q,sigma) + put_price(S-h,K,T,r,q,sigma)) / (h ** 2)
        return gamma