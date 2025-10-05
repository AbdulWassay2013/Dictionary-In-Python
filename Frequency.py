x = {"a": 2, "b": 2, "c": 2, "d": 1}
print("The Original Dictionary ", x)
y = 2
result = 0
for key in x:
    if x[key] == y:
        result = result + 1
print("Frequency Of 2 is", result)
print(x["b"])