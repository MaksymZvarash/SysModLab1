import numpy as np


lambda_fire = 9        # середня кількість пожеж
mean_loss = 5000       # середній збиток
reserve = 105000       # резервний фонд
simulations = 100000   # кількість симуляцій
bankrupt = 0

for _ in range(simulations):

    # нехай кількість пожеж за місяць буде випадковою
    fires = np.random.poisson(lambda_fire)

    # якщо пожеж не сталось
    if fires == 0:
        total_loss = 0
    else:
        # вираховуємо збитки від кожної пожежі
        losses = np.random.exponential(mean_loss, fires)
        total_loss = np.sum(losses)

    # перевірка банкрутства
    if total_loss > reserve:
        bankrupt += 1

# оцінка ймовірності банкрутства
probability = bankrupt / simulations

print("Ймовірність банкрутства:", probability)