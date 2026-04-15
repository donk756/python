'''
Clase para crear alumnos
'''

class Alumno:
    def __init__(
        self,
        cedula: str,
        nombre: str,
        apellido: str,
        edad: int,
        altura: float,
        matricula: float,
        sexo: bool, #True = hembra, False = Masculino
        turno: int, #1 = Mañana, 2 = Tarde, 3 = Noche
        ) -> None:
        self.cedula = cedula
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 
        self.altura = altura
        self.matricula = matricula
        self.sexo = sexo
        self.turno = turno
    
    def getSexo(self) -> str:
        if self.sexo:
            return 'Femenino'
        else:
            return 'Masculino'
    
    
    def get_turno(self) -> str:
         match self.turno:
               case 1: return 'Mañana'
               case 2: return 'Tarde'
               case 3: return 'Noche'
               case _: return 'No tiene turno'          