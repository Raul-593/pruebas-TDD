def add(num1):
    separar = num1.split(",")
    if not num1:
        return 0
    else:
        suma = sum(int(x) for x in separar)
        return suma