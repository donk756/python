'''
Generador de tablas de multiplicar
'''
import utilidades as util

def main() -> None:
    util.encabezado('generador de tablas de multiplicar', 50)
    numero = util.leer_numero('ingresa tu numero', int)
    util.encabezado(f'tabla de multiplicar de {numero}', 50)
    generar_tabla(numero)
    util.encabezado('generar rango de tablas', 50)
    nro_inicial = util.leer_numero('Ingresa el numero de inicio', int)
    nro_final = util.leer_numero('Ingresa el numero final', int)
    util.encabezado(f'tablas de multiplicar del {nro_final}', 50)
    generar_rango_tablas(nro_inicial, nro_final)
    
def generar_tabla(numero: util.Number) -> None:
    for i in range(1,11):
        print(f'{numero} x {i} = {producto(numero, i)}')

def generar_rango_tablas(nro_inicial: util.Number, nro_final: util.Number) -> None:
    for i in range(int(nro_inicial),int(nro_final) + 1):
        for j in range(1,11):
            print(f'{i} x {j} = {producto(i,j)}')
        util.linea(50)     


producto = lambda a, b : a * b          

main()
