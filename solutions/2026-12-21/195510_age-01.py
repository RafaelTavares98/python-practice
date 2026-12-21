# Question: Adult or minor (medium)
# Result: passed in 49 s, 2 runs, 1 submits
# Date: 2026-12-21T22:55:10.319Z

def check_age(age: int) -> str:
    if age < 18:
        return "minor"
    return "adult"


# do not modify below this line
print(check_age(20))
print(check_age(7))
print(check_age(18))
print(check_age(17))
