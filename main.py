from sympy import symbols, simplify, expand, factor

x, y = symbols('x y')
expr = (x + y)**2

expanded_expr = expand(expr)
print("Раскрытое выражение:", expanded_expr)  

factored_expr = factor(expanded_expr)
print("Факторизованное выражение:", factored_expr)