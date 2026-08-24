def add(num1):
    delimiter = num1.replace("\n",",")
    separar = delimiter.split(",")
    if not num1:
        return 0
    else:
        suma = sum(int(x) for x in separar)
        return suma