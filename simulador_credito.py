import argparse

def simular_pago_credito(saldo_inicial, tasa_anual, cuota_base, abono_extra):
    tasa_mensual = tasa_anual / 100 / 12
    pago_total_mensual = cuota_base + abono_extra

    saldo_actual = saldo_inicial
    meses = 0
    intereses_totales = 0

    if pago_total_mensual <= saldo_actual * tasa_mensual:
        print("Error: El pago mensual es menor a los intereses generados. La deuda nunca se cancelará.")
        return

    print(f"--- Ejecutando Simulación de Crédito BAC ---")
    print(f"Saldo Inicial Estimado: ${saldo_inicial:,.2f}")
    print(f"Tasa de Interés Anual: {tasa_anual}%")
    print(f"Aporte Mensual Total: ${pago_total_mensual:,.2f} (Cuota: ${cuota_base} + Extra: ${abono_extra})\n")
    print(f"{'Mes':<6} | {'Pago Interés':<15} | {'Abono Capital':<15} | {'Saldo Restante':<15}")
    print("-" * 60)

    while saldo_actual > 0:
        interes_mes = saldo_actual * tasa_mensual
        abono_capital = pago_total_mensual - interes_mes

        if abono_capital >= saldo_actual:
            abono_capital = saldo_actual
            pago_total_mensual = abono_capital + interes_mes

        saldo_actual -= abono_capital
        intereses_totales += interes_mes
        meses += 1

        if meses % 12 == 0 or saldo_actual == 0:
            print(f"{meses:<6} | ${interes_mes:<14,.2f} | ${abono_capital:<14,.2f} | ${saldo_actual:<14,.2f}")

    anios = meses // 12
    meses_restantes = meses % 12

    print("-" * 60)
    print("--- Resultados Finales ---")
    print(f"Tiempo de cancelación: {meses} meses ({anios} años y {meses_restantes} meses)")
    print(f"Total de intereses pagados durante este periodo: ${intereses_totales:,.2f}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulador de Abonos Extraordinarios a Capital")
    parser.add_argument("--saldo", type=float, default=150000.0, help="Saldo adeudado estimado al 2028 (USD)")
    parser.add_argument("--tasa", type=float, default=9.0, help="Tasa de interés anual estimada (%)")
    parser.add_argument("--cuota", type=float, default=1300.0, help="Cuota mensual base (USD)")
    parser.add_argument("--extra", type=float, default=4000.0, help="Abono extraordinario directo a capital (USD)")

    args = parser.parse_args()
    simular_pago_credito(args.saldo, args.tasa, args.cuota, args.extra)
