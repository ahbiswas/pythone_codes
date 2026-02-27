hist = {'a': 3, 'b': 2}
result = []
for key, value in hist.items():
    result.extend([key] * value)
print(result)