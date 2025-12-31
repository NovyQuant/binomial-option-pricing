import numpy as np
import time

def calculate_payoff(S, K, type_flag):
    if type_flag == 'Call':
        return max(S - K, 0)
    elif type_flag == 'Put':
        return max(K - S, 0)
    else:
        raise ValueError("Invalid Type. Choose 'Call' or 'Put'")
    
def binomial_option_pricing(
    type_flag='Call', 
    style_flag='European', 
    S=100, K=100, T=1, r=0.05, sigma=0.2, N=365):

    start_time = time.time()

    # --- KROK 1: SETUP ---
    dt = T/N
    u = np.exp(sigma*np.sqrt(dt))
    d = 1/u
    p = (np.exp(r*dt) - d) / (u - d)
    df = np.exp(-r*dt)
    
    # --- KROK 2: TERMINAL STOCK PRICES ---
    u_exponents = np.arange(N, -1, -1)
    d_exponents = np.arange(0 , N+1)
    ST = S * (u ** u_exponents) * (d ** d_exponents)
    Payoff = [calculate_payoff(s, K, type_flag) for s in ST]
    Payoff = np.array(Payoff)

    # --- KROK 3: TERMINAL OPTION PAYOFF ---
    n = 0
    while (n < N):
        current_step = N - 1 - n
        option_price = [] 
        if style_flag == 'European': 
            for x in range(len(Payoff) - 1):
                avg = (Payoff[x]  * p + (1 - p) * Payoff[x+1]) * df
                option_price.append(avg)
            Payoff = option_price
            n += 1
        elif style_flag == 'American': 
            for x in range(len(Payoff) - 1):
                avg = (Payoff[x]  * p + (1 - p) * Payoff[x+1]) * df
                S_node = S * (u ** (current_step - x)) * (d ** x)
                intrinsic_val = calculate_payoff(S_node, K, type_flag)
                avg = max(avg, intrinsic_val)
                option_price.append(avg)
            Payoff = option_price
            n += 1
        else: 
            raise ValueError("Invalid Type. Choose 'European' or 'American'")
    option_price = np.array(option_price)
    print(f"{style_flag} {type_flag} Option Price: {option_price.round(4)}")

    end_time = time.time()
            
    # --- KROK 4: OUTPUT ---
    end_time = time.time()
    print(f'Time of computation {end_time - start_time:.4f}s')
    print(f"Number of path considered: {N}")
    return end_time - start_time, N, option_price

binomial_option_pricing(type_flag='Put', style_flag='American', S=100, K=100, T=1, r=0.05, sigma=0.2, N=365)