def F(x, y):
    if x < y or x == 20:
        return 0
    if x == y:
        return 1
    else:
        return F(x -2, y) + F(x -3, y) + F(int(x ** 0.5), y)

print(F(26, 3))