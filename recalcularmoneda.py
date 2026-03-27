from datetime import datetime, timedelta
from tabulate import tabulate
import loadsavefiles

def calcular_gasto(gastos_lista,tasas_cambio):
    





    
    loadsavefiles.limpiar_pantalla()
    print (" ============================================")
    print ("         CALCULAR TOTAL DE GASTOS            ")
    print (" ============================================")
    print ("Seleccione el periodo de calculo: ")
    print ("")
    print ("1. Calcular total diario:  ")
    print ("2. Calcular total semanal:  ")
    print ("3. Calcular total mensual:  ")
    print ("4. Regresar al menu principal")

    print (" =================================================")
    
    try:
        opcion =int(input("Digite la opcion que desea realizar: "))
        
    except ValueError: 
        print(f"Error: Debe digitar una cantidad numerica")
        loadsavefiles.pausa()
        return    
    


    lista_gastos_periodo = []
    totales_por_cop = {
            "Comida": 0,
            "Transporte": 0,
            "Entretenimiento": 0,
            "Otros": 0
        }
    totales_por_usd = {
            "Comida": 0,
            "Transporte": 0,
            "Entretenimiento": 0,
            "Otros": 0
        }
    totales_por_eur = {
            "Comida": 0,
            "Transporte": 0,
            "Entretenimiento": 0,
            "Otros": 0
        }



    if opcion == 1:
        fecha_actual = datetime.now().strftime("%Y-%m-%d")
        for i in gastos_lista:
            if i["fecha"] == fecha_actual:
                lista_gastos_periodo.append(i)



        for i in lista_gastos_periodo:
            if i["moneda"][1]== "COP" :
                totales_por_cop[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="USD":
                totales_por_usd[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="EUR":
                totales_por_eur[i["categoria"]] += i["monto"]

        tasa_cambio_usd=tasas_cambio[0]['tasa']
        tasas_cambio_eur=tasas_cambio[1]['tasa']

        totales_por_cop["Comida"]+= (totales_por_usd["Comida"]*tasa_cambio_usd) + (totales_por_eur["Comida"]*tasas_cambio_eur)
        totales_por_cop["Transporte"]+= (totales_por_usd["Transporte"]*tasa_cambio_usd) + (totales_por_eur["Transporte"]*tasas_cambio_eur)
        totales_por_cop["Entretenimiento"]+= (totales_por_usd["Entretenimiento"]*tasa_cambio_usd) + (totales_por_eur["Entretenimiento"]*tasas_cambio_eur)
        totales_por_cop["Otros"]+= (totales_por_usd["Otros"]*tasa_cambio_usd)+ (totales_por_eur["Otros"]*tasas_cambio_eur)


        print ("")          
        print (f"Los gastos diarios de {fecha_actual} es de {sum(totales_por_cop.values())}")
        print("\nGastos por categoría en moneda base COP :")
        for i,k in totales_por_cop.items():
            print(f"{i}: {k}")
        loadsavefiles.pausa()





    elif opcion == 2:
        fecha_actual = datetime.now() 
        nueva_fecha = fecha_actual - timedelta(days=7)
        for i in gastos_lista:
            fecha_i = datetime.strptime(i["fecha"], "%Y-%m-%d")
            if nueva_fecha<=fecha_i<=fecha_actual:
                lista_gastos_periodo.append (i)
    

        for i in lista_gastos_periodo:
            if i["moneda"][1]== "COP" :
                totales_por_cop[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="USD":
                totales_por_usd[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="EUR":
                totales_por_eur[i["categoria"]] += i["monto"]

        tasa_cambio_usd=tasas_cambio[0]['tasa']
        tasas_cambio_eur=tasas_cambio[1]['tasa']

        totales_por_cop["Comida"]+= (totales_por_usd["Comida"]*tasa_cambio_usd) + (totales_por_eur["Comida"]*tasas_cambio_eur)
        totales_por_cop["Transporte"]+= (totales_por_usd["Transporte"]*tasa_cambio_usd) + (totales_por_eur["Transporte"]*tasas_cambio_eur)
        totales_por_cop["Entretenimiento"]+= (totales_por_usd["Entretenimiento"]*tasa_cambio_usd) + (totales_por_eur["Entretenimiento"]*tasas_cambio_eur)
        totales_por_cop["Otros"]+= (totales_por_usd["Otros"]*tasa_cambio_usd)+ (totales_por_eur["Otros"]*tasas_cambio_eur)


        print ("")          
        print (f"Los gastos diarios de los ultimos 7 dias son {sum(totales_por_cop.values())}")
        print("\nGastos por categoría en moneda base COP :")
        for i,k in totales_por_cop.items():
            print(f"{i}: {k}")
        loadsavefiles.pausa()





    elif opcion == 3:
        
        fecha_actual = datetime.now()
        inicio_mes = fecha_actual.replace(day=1)

        for i in gastos_lista:
            fecha_i = datetime.strptime(i["fecha"], "%Y-%m-%d")
            if inicio_mes <= fecha_i <= fecha_actual:
                lista_gastos_periodo.append(i)
        
        for i in lista_gastos_periodo:
            if i["moneda"][1]== "COP" :
                totales_por_cop[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="USD":
                totales_por_usd[i["categoria"]] += i["monto"]
            elif i["moneda"][1]=="EUR":
                totales_por_eur[i["categoria"]] += i["monto"]

        tasa_cambio_usd=tasas_cambio[0]['tasa']
        tasas_cambio_eur=tasas_cambio[1]['tasa']

        totales_por_cop["Comida"]+= (totales_por_usd["Comida"]*tasa_cambio_usd) + (totales_por_eur["Comida"]*tasas_cambio_eur)
        totales_por_cop["Transporte"]+= (totales_por_usd["Transporte"]*tasa_cambio_usd) + (totales_por_eur["Transporte"]*tasas_cambio_eur)
        totales_por_cop["Entretenimiento"]+= (totales_por_usd["Entretenimiento"]*tasa_cambio_usd) + (totales_por_eur["Entretenimiento"]*tasas_cambio_eur)
        totales_por_cop["Otros"]+= (totales_por_usd["Otros"]*tasa_cambio_usd)+ (totales_por_eur["Otros"]*tasas_cambio_eur)


        print ("")          
        print (f"Los gastos diarios del mes actual es de {sum(totales_por_cop.values())}")
        print("\nGastos por categoría en moneda base COP :")
        for i,k in totales_por_cop.items():
            print(f"{i}: {k}")
        loadsavefiles.pausa()    

    
    elif opcion == 4:
        print("Volviendo al menu")
        loadsavefiles.pausa()
        return
    else:
        print("Opcion no valida")
        loadsavefiles.pausa()
        return

