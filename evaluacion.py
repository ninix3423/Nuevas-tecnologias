TARIFA_0_150 = 320.45
TARIFA_151_250 = 450.75
TARIFA_251_350 = 501.65
TARIFA_MAS_350 = 600.50

cargo_fijo = {
    1: 13550,
    2: 14280,
    3: 15485,
    4: 17090,
    5: 19895,
    6: 22530
}

descuentos = {
    1: 0.30,
    2: 0.27,
    3: 0.18
}

def calcular_recibo():
    print("=" * 60)
    print("       ENEL COLOMBIA - CÁLCULO DE RECIBO DE ENERGÍA")
    print("=" * 60)

    while True:
        cuenta = input("Ingrese Número de Cuenta (6 dígitos): ")
        if cuenta.isdigit() and len(cuenta) == 6:
            numero_cuenta = int(cuenta)
            break
        print("Error: Debe ser un número de 6 dígitos. Intente nuevamente.")

    while True:
        try:
            estrato = int(input("Ingrese Estrato Socioeconómico (1 - 6): "))
            if 1 <= estrato <= 6:
                break
            print("Error: El estrato debe estar entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    while True:
        try:
            print("\nTipos de Servicio:")
            print("  1 -> Residencial")
            print("  2 -> Comercial")
            print("  3 -> Industrial")
            tipo_servicio = int(input("Ingrese Tipo de Servicio (1 - 3): "))
            if tipo_servicio in [1, 2, 3]:
                break
            print("Error: Tipo de servicio inválido.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

    while True:
        try:
            consumo_kwh = float(input("Ingrese Cantidad de kWh Consumidos: "))
            if consumo_kwh >= 0:
                break
            print("Error: El consumo no puede ser negativo.")
        except ValueError:
            print("Error: Debe ingresar un valor numérico.")

    if consumo_kwh <= 150:
        valor_consumo = consumo_kwh * TARIFA_0_150
    elif consumo_kwh <= 250:
        valor_consumo = consumo_kwh * TARIFA_151_250
    elif consumo_kwh <= 350:
        valor_consumo = consumo_kwh * TARIFA_251_350
    else:
        valor_consumo = consumo_kwh * TARIFA_MAS_350

    cf = cargo_fijo[estrato]

    total_sin_descuento = valor_consumo + cf

    descuento = descuentos[tipo_servicio]
    valor_descuento = total_sin_descuento * descuento
    total_a_pagar = total_sin_descuento - valor_descuento

    nombres_servicio = {1: "Residencial", 2: "Comercial", 3: "Industrial"}

    print("\n" + "=" * 60)
    print("                 RESUMEN DEL RECIBO")
    print("=" * 60)
    print(f"Número de Cuenta      : {numero_cuenta:06d}")
    print(f"Estrato Socioeconómico: {estrato}")
    print(f"Tipo de Servicio      : {nombres_servicio[tipo_servicio]}")
    print(f"Consumo Registrado    : {consumo_kwh:.2f} kWh")
    print("-" * 60)
    print(f"Valor por Consumo     : $ {valor_consumo:,.2f} COP")
    print(f"Cargo Fijo (Estrato {estrato}) : $ {cf:,.2f} COP")
    print(f"Subtotal              : $ {total_sin_descuento:,.2f} COP")
    print(f"Descuento ({descuento*100:.0f}%)         : -$ {valor_descuento:,.2f} COP")
    print("-" * 60)
    print(f"TOTAL A PAGAR         : $ {total_a_pagar:,.2f} COP")
    print("=" * 60)


if __name__ == "__main__":
    calcular_recibo()