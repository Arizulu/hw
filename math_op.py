def calc_add(x, y):
    return x + y
def calc_subtract(x, y):
    return x - y
def calc_multiply(x, y):
    return x * y
def calc_divide(x, y):
    if y == 0:
        #return "Division by zero is impossible"
        return float('inf')
    return x / y
def calc_pow(x, y):
    abs_x = abs(x)
    abs_y = abs(y)
    if abs_x > 1 and abs_y > 1000000:
        return float('inf')
    if abs_x < 1 and abs_y > 1000000:
        return 0.0
    try:
        return x ** y
    except OverflowError:
        return float('inf')