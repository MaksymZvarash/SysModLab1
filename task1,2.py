import numpy as np

n = 200

# 1 - Пуассона
poisson_data = np.random.poisson(lam=4, size=n)

# 2 - Геометричний
geometric_data = np.random.geometric(p=0.3, size=n)

# 3 - Біноміальний
binomial_data = np.random.binomial(n=10, p=0.5, size=n)

# 4 - Експоненціальний
exponential_data = np.random.exponential(scale=1, size=n)

# 5 - Парето
pareto_data = np.random.pareto(a=3, size=n)

# 6 - Рівномірний
a, b = 2, 8
uniform_data = np.random.uniform(a, b, size=n)

# 7 - Нормальний
a = 5          # математичне сподівання
sigma = 2      # стандартне відхилення
normal_data = np.random.normal(loc=a, scale=sigma, size=n)

# Перші 10 значень кожного розподілу
print("Розподіл Пуассона:", poisson_data[:10])
print("Геометричний розподіл:", geometric_data[:10])
print("Біномінальний розподіл:", binomial_data[:10])
print("Експоненціальний розподіл:", exponential_data[:10])
print("Розподіл Парето:", pareto_data[:10])
print("Рівномірний розподіл:", uniform_data[:10])
print("Нормальний розподіл:", normal_data[:10])