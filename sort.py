def sort_names(list):
  list.sort(reverse=True)

list = [5, 2, 3, 1, 4]
list.append(7)
list.append(0)

y = sort_names(list)

print(list)
print(list.index(2))
