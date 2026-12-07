def func_duplicate_removed(data):
     deduplicated = {}
     for key,value in data.items():
         if value not in deduplicated.values():
             deduplicated[key] = value
         else:
             pass
     return deduplicated

data = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 20
  }
duplicate_removed = func_duplicate_removed(data)
print(duplicate_removed)
