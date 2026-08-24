def add(num1):
    if not num1:
        return 0
    if num1.startswith("//"):
        delimitador, numeros = num1.split("\n",1)
        delimitador = delimitador.replace("//","").strip()
        numeros = numeros.split(delimitador)
        suma = sum(int(x) for x in numeros)
        return suma
    else:
        delimiter = num1.replace("\n",",")
        separar = delimiter.split(",")
        numeros = [int(x) for x in separar]
        negativos = [x for x in numeros if x < 0]
        mensaje_negativos = ", ".join(str(x) for x in negativos)
        if negativos:
            raise ValueError(f"Numeros Negativos no permitidos: {mensaje_negativos}")
        else:
            suma = sum(int(x) for x in separar)
            return suma