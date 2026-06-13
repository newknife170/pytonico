'''
Clase para crear el objeto presupuesto
'''

class Presupuesto:
    def __init__(self, nombre: str, web: str, email: str) -> None:
        self.nombre = nombre
        self.web = web
        self.email = email
        self.titulo = 'Presupuesto'
        
    def __str__(self) -> str:
        datos: str = (
            f'Empresa: {self.nombre.upper()} |'
            f' Web de la Empresa: {self.web} |'
            f' Email de la empresa: {self.email}'
        )
        
        return datos
    
    def crear_numero_presupuesto(self):
        with open('./contador.txt', '+r') as contador:
            ultimo_numero: int = int(contador.read())
            nuevo_numero: int = ultimo_numero + 1
            contador.seek(0)
            contador.write(str(nuevo_numero))
            self.numero = nuevo_numero
            
    def entrada_datos_basicos(self):
        print('═' * 100)
        print('Ingreso de datos basicos'.upper().center(100))
        print('═' * 100)
        self.fecha = input('Ingresa la fecha: ')
        self.empresa = input('Ingresa la empresa: ')
        self.cliente = input('Ingresa el cliente: ')
        self.limite = input('Fecha de caducidad: ')
        