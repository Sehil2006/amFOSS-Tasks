test = "MCMXCIV"
values = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}
x = 0

for i in range(len(test)):
    val = values[test[i]]
    if i + 1 < len(test) and val < values[test[i + 1]]:
        x -= val
    else:
        x += val

print("Result:", x)