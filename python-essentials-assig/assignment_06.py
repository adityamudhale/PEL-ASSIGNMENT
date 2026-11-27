while True:
    p = input("Enter dummy password: ")

    if p.lower() == "stop":
        break

    u = any(c.isupper() for c in p)
    l = any(c.islower() for c in p)
    d = any(c.isdigit() for c in p)

    if len(p) >= 8 and u and l and d:
        print("Strong password")
    else:
        print("Weak password")
