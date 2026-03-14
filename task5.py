import numpy as np

S0 = 100      # початкова ціна
mu = 0.05     # коефіцієнт зростання
sigma = 0.2   # волатильність
n = 20        # кількість кроків
dt = 1        # крок часу
S = [S0]

for t in range(1, n + 1):
    
    # приріст вінерівського процесу
    W = np.random.normal(0, np.sqrt(dt))
    
    # обчислення наступної ціни
    St = S[-1] * np.exp((mu - (sigma**2)/2) * dt + sigma * W)
    
    S.append(St)

for i in range(1, n + 1):
    print(f"S{i} =", S[i])