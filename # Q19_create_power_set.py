# Q19_create_power_set

main_set = {1, 2, 3}
power_set = [[]]

for item in main_set:
    power_set += [subset + [item] for subset in power_set]

print("Power set:", power_set)
