# Actividad 1: Mejorando la calculadora
def sumar(a,b):
    return a + b

def restar(a,b):
    return a - b

def multiplicar(a,b):
    return a * b

def dividir(a,b):
    if b == 0:
        raise ValueError("Error: No se puede dividir por cero")
    return a / b