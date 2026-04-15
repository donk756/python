'''
juego de adivinar el número
''' 

import utilidades as util 
from random import randint

def main() -> None:
    secreto = randint(1,30)
    numero = 0
    alias: str = ''
    util.encabezado('Adivina el numero', 50)
    alias = util.leer_texto('Ingresar usuario', 'usuario')    
    print(f'alias: {alias}')
    util.linea(50)
    jugar(secreto, numero, alias)
    
    
def jugar(secreto: util.Number, numero: util.Number, alias: str) -> None:  
    alias = alias.upper()
    intentos = 1
    while numero !=secreto:
        numero = util.leer_numero('Ingresa tu numero', int)
        intentos = 1
        
        if intentos == 4:
            msj = 'perdiste el numero secreto era el'
            util.linea(50)
            print(f'{alias.upper}, {msj}: {secreto}')
            util.linea(50)
            break
        
        if numero > secreto:
            msj = 'Tu numero es mayor'
            print(f'{alias}, {msj}')
        
        elif numero < secreto:
            msj = 'Tu numero es menor que el secreto'
            print(f'{alias}, {msj}')
        
        else:
            msj = 'Felicitaciones ganaste'
            util.linea(50)
            print(f'{alias}, {msj}')
        
            
        
                


main()
