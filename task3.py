import numpy as np

contracts = 10          # кількість договорів
p_death = 0.02          # ймовірність смерті
payment = 100000        # страхова виплата
capital = 200000        # капітал фонду
simulations = 100000    # кількість симуляцій

# кількість смертей
deaths = np.random.binomial(contracts, p_death, simulations)

# виплати
losses = deaths * payment

# перевірка банкрутства
bankruptcies = losses > capital

# його ймовірність
prob_bankruptcy = np.mean(bankruptcies)

print("Ймовірність банкрутства:", prob_bankruptcy)

# пошук мінімального капіталу для ризику
capital_test = 0
step = payment

while True:
    bankruptcies = (losses > capital_test)
    prob = np.mean(bankruptcies)
    
    if prob < 0.05:
        break
        
    capital_test += step

print("Мінімальний капітал для ризику < 5%:", capital_test)
print("Ймовірність банкрутства при цьому капіталі:", prob)