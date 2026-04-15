'''
Funciones de utilidad
'''
from typing import Callable

def linea(largo: int) -> None:
    print('═' * largo)

def encabezado(titulo: str, largo: int) -> None:
    linea(largo)
    print(titulo.upper().center(largo))
    linea(largo)

Number = int | float
def leer_numero(msj: str, fn : Callable) -> Number:
    while True:
        try:
            numero = fn(input(msj + ': '))
            return numero
        except ValueError:
            print('Debe escribir un numero entero...')


def leer_texto(msj: str, aviso: str) -> str:
    while True: 
        text = input(f'{msj}: ')
        if text.strip():
            return text.strip()
        else:
            print(f'debe escribir usuario {aviso}')                         