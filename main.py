# 1
x = lambda a, b:a if a > b else b
print(x(2, 9))

# 2
s = lambda a: a if a >= 0 else -a
print(s(-3))

# 3
s = lambda a, c, b: a+ c + b
print(s(3, 8, 9))

# 4
s = lambda a, b: a % b
print(s(17, 5))

# 5
s = lambda faran: faran * 9/5 + 32

t = 100
res = s(t)
print(res)

# 6
s = lambda a, b:0 if a == b else  (a if a < b else b)
print(s(8, 8))

# 7
a = lambda a: "juft" if a % 2 == 0 else "Toq"
print(a(9))

# 8
s = lambda a, b: a + b
print(s(4, 9))

# 9
s = lambda a, b, c: a if a >= b and a >= c else (b if b >= a and b >= c else c)
print(s(3, 6, 8))

# 10
s = lambda a: len(str(a))
print(s(783658365))

# 11
s = lambda a, b: True if a % b == 0 else False
print(s(3, 3))

# 12
s = lambda a: c * a * a
c = 3.14
print(s(5))

# 13
s = lambda a, b: (a - b) ** 2
print(s(9, 8))

#14-m
i = lambda y: (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
print(i(2024))

#15-m
i = lambda a, b, c: "teng tomonli" if a == b == c else ("teng yonli" if a == b or b == c or a == c else "oddiy")
print(i(3, 3, 5))
