# Function that returns the names of all tests that failed at least twice, sorted alphabetically.
def repeated_failures(logs: list[tuple[str,str]]) -> list[str]:
    failed = dict()
    repeated_failed = list()

    for test, status in logs:
        if status == "FAIL":
            failed[test] = failed.get(test, 0) + 1
    
    for key, value in failed.items():
        if value > 1:
            repeated_failed.append(key)

    return repeated_failed

print(repeated_failures([
    ("login", "PASS"),
    ("checkout", "FAIL"),
    ("login", "FAIL"),
    ("checkout", "FAIL"),
    ("signup", "PASS"),
    ("login", "FAIL"),
    ("search", "FAIL")
]))
# ["checkout", "login"]

print(repeated_failures([
    ("login", "PASS"),
    ("login", "FAIL")
]))
# []

print(repeated_failures([
    ("api", "FAIL"),
    ("api", "FAIL"),
    ("api", "PASS")
]))
# ["api"]

print(repeated_failures([]))
# []