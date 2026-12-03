def cramer(a1, b1, c1, a2, b2, c2):
    """Розв'язує систему a1*x + b1*y = c1, a2*x + b2*y = c2 методом Крамера."""
    d = a1 * b2 - a2 * b1      # головний визначник
    dx = c1 * b2 - c2 * b1     # визначник для x
    dy = a1 * c2 - a2 * c1     # визначник для y
    if d != 0:
        return dx / d, dy / d
    return None               


print("Введіть коефіцієнти системи")
a1 = float(input("a1 = "))
b1 = float(input("b1 = "))
c1 = float(input("c1 = "))
a2 = float(input("a2 = "))
b2 = float(input("b2 = "))
c2 = float(input("c2 = "))

res = cramer(a1, b1, c1, a2, b2, c2)

if res is None:
    print("Визначник дорівнює 0: єдиного розв'язку немає")
else:
    print(f"x = {res[0]:.3f}, y = {res[1]:.3f}")
