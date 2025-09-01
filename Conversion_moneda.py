 # Paso 1: Buscar el valor actual del euro y dolar con respecto al peso mexicano


tipo_cambio_eur_a_mxn = 22.5
tipo_cambio_usd_a_mxn = 19.5

    #Paso 2: Solicitar al usuario el tipo de conversion (euro a mex o dolar a mex)
tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR/USD): ")

monto_a_convertir = float(input("ingrese el monto a convertir: ")) 

if tipo_conversion.upper() == "EUR":
   resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
   print("El resultado de la conversion de EUR a MXN es: ", resultado)

elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es: ", resultado)
else:
    print("Tipo de moneda no soportada. Por favor ingrese EUR o USD ")