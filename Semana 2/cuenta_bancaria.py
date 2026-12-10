class CuentaBancaria:
    """Clase que representa una cuenta bancaria básica."""

    def __init__(self, titular, numero_cuenta, saldo=0.0):
        # Atributo 1: Nombre del dueño de la cuenta
        self.titular = titular
        
        # Atributo 2: Número único de identificación de la cuenta
        self.numero_cuenta = numero_cuenta
        
        # Atributo 3: Saldo actual (inicia en 0 si no se especifica)
        # El guion bajo (_) indica que es un atributo interno/privado por convención
        self._saldo = saldo 

    # Método 1: Depositar dinero en la cuenta
    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"✅ Se han depositado ${monto:.2f}. Nuevo saldo: ${self._saldo:.2f}")
        else:
            print("⚠️ El monto a depositar debe ser mayor a cero.")

    # Método 2: Retirar dinero de la cuenta
    def retirar(self, monto):
        if 0 < monto <= self._saldo:
            self._saldo -= monto
            print(f"💸 Se han retirado ${monto:.2f}. Nuevo saldo: ${self._saldo:.2f}")
        elif monto > self._saldo:
            print("⚠️ Fondos insuficientes para realizar este retiro.")
        else:
            print("⚠️ El monto a retirar debe ser mayor a cero.")

    # Método extra opcional para mostrar información (ayuda a visualizar los objetos)
    def mostrar_info(self):
        print(f"\n--- Información de la Cuenta ---")
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo actual: ${self._saldo:.2f}")
        print("--------------------------------\n")


# Bloque principal del programa
if __name__ == "__main__":
    # Creación del Objeto 1
    cuenta_ahorros = CuentaBancaria("Randolph Wong", "1020304050", 500.00)
    
    # Creación del Objeto 2
    cuenta_corriente = CuentaBancaria("María López", "9876543210", 1200.50)

    # Uso de los métodos con el Objeto 1
    cuenta_ahorros.mostrar_info()
    cuenta_ahorros.depositar(150.00)
    cuenta_ahorros.retirar(50.00)

    # Uso de los métodos con el Objeto 2
    cuenta_corriente.mostrar_info()
    cuenta_corriente.retirar(2000.00) # Prueba de validación (fondos insuficientes)