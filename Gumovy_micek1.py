
v = 39.24
h = 2.00
k = 0.89
C = 0.80

print("Pro index 0:")
print("h0 = " + str(h))
print("v0 = " + str(v))
print("-" * 20)

for i in range(1, 11):
    h = C * h
    v = k * v

    print("Pro index " + str(i) + ":")
    print("h" + str(i) + " = " + str(h))
    print("v" + str(i) + " = " + str(v))
    print("-" * 20)
