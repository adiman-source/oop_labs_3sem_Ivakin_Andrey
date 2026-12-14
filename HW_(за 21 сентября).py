# Задание 4
class Matrix():
    def __init__(self, rows):
        self.rows = rows
    def __len__(self):
        return len(self.rows)
    def __getitem__(self, index):
        return self.rows[index]
    def __contains__(self, value):
        for row in self.rows:
            if value in row:
                return True
        return False
m = Matrix([[1, 2], [3, 4]])
print(len(m))
print(m[0])
print(3 in m)
print(9 in m)

# Задание 5
class Fibonacci():
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        cur = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return cur

for num in Fibonacci(7):
    print(num, end=" ")
print()
# 0 1 1 2 3 5 8

# Задание 6
class Discount():
    def __init__(self, percent):
        self.percent = percent
    def __call__(self, price):
        return price*(1 - self.percent*0.01)
    def __enter__(self):
        print("Скидка активирована")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Скидка закончилась")

with Discount(20) as d:
    print(d(1000))   # 800.0
# Скидка активирована
# 800.0
# Скидка закончилась