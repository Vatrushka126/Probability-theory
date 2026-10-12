import numpy as np
from scipy.stats import binom, norm, poisson

n = 9
p = 0.2

p4 = binom.pmf(4, n, p)
print(f"1) P(4) = {p4:.4f}")

p1 = binom.cdf(1, n, p)
p2 = binom.cdf(2, n, p)
p3 = 1 - binom.cdf(1, n, p)

print(f"2а) P(m < 2) = {p1:.4f}")
print(f"2б) P(m <= 2) = {p2:.4f}")
print(f"2в) P(m >= 2) = {p3:.4f}")

k = np.arange(n + 1)
pr = binom.pmf(k, n, p)
m = k[np.isclose(pr, np.max(pr))]
print(f"2г) Наивероятнейшее число пакетов: {m}")

n = 10000
p = 0.0002
l = n * p

p3 = poisson.pmf(3, l)
p4 = 1 - poisson.cdf(2, l)

print(f"\n1а) Повреждено ровно 3: {p3:.4f}")
print(f"1б) Повреждено >= 3: {p4:.4f}")

p5 = poisson.pmf(3, l)
p6 = poisson.cdf(3, l)

print(f"2а) Не повреждено 9997: {p5:.4f}")
print(f"2б) Не повреждено >= 9997: {p6:.4f}")

n = 1000
p = 0.5
mu = n * p
s = np.sqrt(n * p * (1 - p))

z1 = (480 - mu) / s
p1 = norm.pdf(z1) / s
print(f"\nа) Ровно 480 предприятий: {p1:.4f}")

z2 = (500 - mu) / s
p2 = norm.pdf(z2) / s
print(f"б) Наивероятнейшее число (500): {p2:.4f}")

z3 = (1000 - mu) / s
p3 = norm.cdf(z3) - norm.cdf(z1)
print(f"в) Не менее 480 предприятий: {p3:.4f}")

z4 = (520 - mu) / s
p4 = norm.cdf(z4) - norm.cdf(z1)
print(f"г) От 480 до 520 предприятий: {p4:.4f}")

