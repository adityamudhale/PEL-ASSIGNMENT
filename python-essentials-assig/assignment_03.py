a = ["Python", "DSA", "DBMS"]

print("Original list:", a)

b = input("Enter new assignment: ")
a.append(b)

c = input("Enter completed assignment: ")

if c in a:
    a.remove(c)
else:
    print("Assignment not found")

print("Updated list:", a)
