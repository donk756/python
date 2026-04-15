'''
Registro de alumnos
'''
import utilidades as util
from paquete.alumno import Alumno

def main() -> None:
    alumno = Alumno(
        '26.145.894',
        'anabel',
        'rodriguez',
        23,
        1.74,
        1245.66,
        False,
        1
    )
    
    ver_datos(alumno)
    
def ver_datos(alumno: Alumno) -> None:
    util.encabezado('datos del alumno', 50)
    print(f'cédula: {alumno.cedula}')
    nombreCompleto = f'{alumno.nombre} {alumno.apellido}'
    print(f'Nombre del alumno: {nombreCompleto.upper()}')
    print(f'Edad del alumno: {alumno.edad} años')
    print(f'La altura del alumno: {alumno.altura}')
    print(f'La matricula del alumno: {alumno.matricula}')
    print(f'Sexo: {alumno.getSexo()} (True = hembra, False = Masculino)')
    print(f'Turno: {alumno.get_turno()}')
    util.linea(50)

main()
