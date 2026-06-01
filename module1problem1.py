#Problem 1
A = set()
for x in range(5,151,5):
    A.add(x)

B = set()
for x in range(1,11):
    B.add(x * x)

C = set()
for x in range(3, 101, 3):
    C.add(x)

print("A =", sorted(A))
print("B =", sorted(B))
print("C =", sorted(C))

print("A union B =", sorted(A.union(B)))
print("A intersection C =", sorted(A.intersection(C)))
print("B - A =", sorted(B.difference(A)))
print("B union C =", sorted(B.union(C)))
print("A - B =", sorted(A.difference(B)))