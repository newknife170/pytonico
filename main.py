from paquete.presupuestos import Presupuesto

def main():
    #print("hello from presupuestos")
    presupuesto = Presupuesto(
        nombre='panaderias el gordo C.A.',
        web='www.panaderiaselgordo.com',
        email='panaderiaselgordo@gmail.com',
    )
    print(presupuesto)
    presupuesto.crear_numero_presupuesto()
    print(presupuesto.numero)
    presupuesto.entrada_datos_basicos()
    
if __name__ == "__main__":
    main()