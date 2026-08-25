def add(num1):
    if not num1:
        return 0

    if num1.startswith("//"):
        delimiter, numeros = num1.split("\n",1)
        delimiter = delimiter.replace("//","")
    else:
        delimiter = ","
        numeros = num1.replace("\n", delimiter)

    separar = numeros.split(delimiter)
    num_int = [int(x) for x in separar]
    negativos = [x for x in num_int if x <0]
    mensaje_negativos = ", ".join(str(x) for x in negativos)

    if negativos:
        raise ValueError(f"No se permiten valores negativos: {mensaje_negativos}")
    else:
        return sum(num_int)

