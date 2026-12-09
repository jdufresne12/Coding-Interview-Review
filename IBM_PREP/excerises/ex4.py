def whoPassed(names: list[str], scores: list[int]) -> dict:
    passed = dict(zip(names, scores))
    
    for key, value in list(passed.items()):
        if value < 70:
            passed.pop(key)
            
    return passed

names = ["John", "Alex", "Sarah", "Mike", "Emily"]
scores = [85, 62, 94, 55, 78]

print(whoPassed(names, scores))

# QUESTION
# What is the difference between set and tuple