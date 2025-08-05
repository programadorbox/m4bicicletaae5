from datetime import datetime

# Excepciones personalizadas
class BikeUnavailableError(Exception):
    pass
#cuando no esta disponible 
class InvalidReservationError(Exception):
    pass
#cuando la fecha de inicio es mayor que la del fin

# Clase Bike
class Bike:
    def __init__(self, modelo):
        self.modelo = modelo
        self.estado = "disponible"

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in ["disponible", "ocupado"]:
            raise ValueError("Estado inválido para la bicicleta")
        self.estado = nuevo_estado

    def __str__(self):
        return f"Bike(modelo='{self.modelo}', estado='{self.estado}')"
    #disponible u ocupado

# Clase Reservation
class Reservation:
    tarifa_por_hora = 10000  # Atributo de clase

    def __init__(self, bike, cliente, inicio, fin):
        if inicio >= fin:
            raise InvalidReservationError("La fecha de inicio debe ser menor que la de fin")
        if bike.estado != "disponible":
            raise BikeUnavailableError("La bicicleta no está disponible")

        self.bike = bike
        self.cliente = cliente
        self.inicio = inicio
        self.fin = fin
        self.duracion = self._calcular_duracion()
        self.precio = self.duracion * self.tarifa_por_hora
        self.estado = "activa"

        self.bike.cambiar_estado("ocupado")

    def _calcular_duracion(self):
        duracion = (self.fin - self.inicio).total_seconds() / 3600
        return round(duracion)

    def finalizar(self):
        self.estado = "completada"
        self.bike.cambiar_estado("disponible")
        precio_formateado = f"${self.precio:,.0f}".replace(",", ".")
        print(f"[INFO] Reserva finalizada. Total cobrado: {precio_formateado}")


    def __str__(self):
        precio_formateado = f"${self.precio:,.0f}".replace(",", ".")
        return f"Reserva(cliente='{self.cliente}', estado='{self.estado}', precio={precio_formateado})"


# Bloque principal
if __name__ == "__main__":
    # Crear bicicleta
    bici1 = Bike("MountainBike 3000")
    print("[INFO] Bicicleta creada:", bici1)
    # Salida esperada:
    # [INFO] Bicicleta creada: Bike(modelo='MountainBike 3000', estado='disponible')

    # Crear reserva válida
    try:
        inicio = datetime(2025, 8, 6, 9, 0)
        fin = datetime(2025, 8, 6, 13, 0)
        reserva1 = Reservation(bici1, "Carlos", inicio, fin)
        print("[OK] Reserva creada:", reserva1)
        # Salida esperada:
        # [OK] Reserva creada: Reserva(cliente='Carlos', estado='activa', precio=40000)
    except (BikeUnavailableError, InvalidReservationError) as e:
        print("[ERROR]", e)
    finally:
        print("[LOG] Intento de crear primera reserva\n")
        # Salida esperada:
        # [LOG] Intento de crear primera reserva

    # Intentar reservar la misma bicicleta (debe fallar)
    try:
        reserva2 = Reservation(bici1, "Ana", inicio, fin)
    except (BikeUnavailableError, InvalidReservationError) as e:
        print("[ERROR] No se pudo reservar nuevamente:", e)
        # Salida esperada:
        # [ERROR] No se pudo reservar nuevamente: La bicicleta no está disponible
    finally:
        print("[LOG] Intento de segunda reserva\n")
        # Salida esperada:
        # [LOG] Intento de segunda reserva

    # Intentar crear reserva con fechas inválidas
    try:
        inicio_mal = datetime(2025, 8, 6, 15, 0)
        fin_mal = datetime(2025, 8, 6, 13, 0)
        reserva3 = Reservation(bici1, "Luis", inicio_mal, fin_mal)
    except (BikeUnavailableError, InvalidReservationError) as e:
        print("[ERROR] Reserva con fechas inválidas:", e)
        # Salida esperada:
        # [ERROR] Reserva con fechas inválidas: La fecha de inicio debe ser menor que la de fin
    finally:
        print("[LOG] Intento de reserva con fechas inválidas\n")
        # Salida esperada:
        # [LOG] Intento de reserva con fechas inválidas

    # Finalizar reserva original
    print("[INFO] Finalizando la reserva original...")
    reserva1.finalizar()
    # Salida esperada:
    # [INFO] Reserva finalizada. Total cobrado: 40 unidades.
    
    print("[INFO] Estado de la bicicleta:", bici1)
    # Salida esperada:
    # [INFO] Estado de la bicicleta: Bike(modelo='MountainBike 3000', estado='disponible')

    # Crear nueva reserva ahora que la bici está libre
    try:
        nueva_inicio = datetime(2025, 8, 6, 15, 0)
        nueva_fin = datetime(2025, 8, 6, 18, 0)
        reserva4 = Reservation(bici1, "Camila", nueva_inicio, nueva_fin)
        print("[OK] Nueva reserva creada:", reserva4)
        # Salida esperada:
        # [OK] Nueva reserva creada: Reserva(cliente='Camila', estado='activa', precio=30000)
    except (BikeUnavailableError, InvalidReservationError) as e:
        print("[ERROR]", e)
    finally:
        print("[LOG] Intento de nueva reserva luego de finalizar la anterior\n")
        # Salida esperada:
        # [LOG] Intento de nueva reserva luego de finalizar la anterior

    # Estado final
    print("\n--- ESTADO FINAL ---")
    print("Bicicleta:", bici1)
    print("Reserva 1:", reserva1)
    print("Reserva 4:", reserva4)
    # Salida esperada:
    # --- ESTADO FINAL ---
    # Bicicleta: Bike(modelo='MountainBike 3000', estado='ocupado')
    # Reserva 1: Reserva(cliente='Carlos', estado='completada', precio=40000)
    # Reserva 4: Reserva(cliente='Camila', estado='activa', precio=30000)
