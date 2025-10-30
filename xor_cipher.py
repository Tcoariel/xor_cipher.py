import random

def xor_cifrado(texto, clave):
    resultado = ""
    for i in range(len(texto)):
        resultado += chr(ord(texto[i]) ^ clave[i])
    return resultado

texto = "Hola"
clave = [random.randint(0, 1) for _ in range(len(texto))]
print("Clave generada:", clave)

cifrado = xor_cifrado(texto, clave)
print("Texto cifrado:", cifrado)

descifrado = xor_cifrado(cifrado, clave)
print("Texto descifrado:", descifrado)
