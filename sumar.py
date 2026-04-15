'''
Mi primer programa en python
este programa suma dos numeros enteros
'''
import utilidades as util

def main() -> None:

    util.encabezado('sumar numeros', 36)

    numero1 = util.leer_numero('Ingresa primer numero', int)
    numero2 = util.leer_numero('Ingresa segundo numero', int)
    numero3 = util.leer_numero('Ingresa tercer numero', int)
    numero4 = util.leer_numero('Ingresa cuarto numero', int)

    suma = calcular_suma(numero1, numero2, numero3, numero4)

    util.linea(36)
    print('La suma es', suma)
    util.linea(36)
Number = int | float
def calcular_suma(*numeros: Number ) -> Number:
    return sum(numeros)

main()