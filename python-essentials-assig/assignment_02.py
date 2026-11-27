EARTH = 9.81
MOON = 1.62

def weight(m, g):
    return m*g

m = float(input("Enter mass: "))

print("Earth weight:", weight(m, EARTH))
print("Moon weight:", weight(m, MOON))
