# Q22_find_duplicate_elements_in_list

data = [3, 5, 5, 7, 7, 7, 9, 9, 9, 9, 11]
repeated = {n for n in data if data.count(n) > 1}
print(repeated)
