# Last updated: 11/30/2026, 11:22:53 AM
1class Cashier:
2    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
3        self.n = n
4        self.orders = 0
5        self.discount = discount / 100
6        mx = max(products) + 1
7        self.products = [0] * mx
8        for i in range(len(products)):
9            self.products[products[i]] = prices[i]
10
11    def getBill(self, product: list[int], amount: list[int]) -> float:
12        self.orders = (self.orders + 1) % self.n
13        total = sum([self.products[product[i]] * amount[i] for i in range(len(product))])
14        return total - (total * self.discount) if self.orders == 0 else total