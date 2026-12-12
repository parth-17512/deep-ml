def typical_person(salaries):
    salaries = sorted(salaries)
    n = len(salaries)

    if n % 2 == 0:
        return (salaries[n // 2 - 1] + salaries[n // 2]) / 2

    return salaries[n // 2]