import hashlib
from os import system
import time

def encryptacion ():
    escondida = open("almacen_de_datos.txt","w")
    copia = open("passwords_debiles_test.txt", "w")
    with open("contraseñas_comunes.txt","r") as debiles:
        contador = 1
        for password in debiles.readlines():
            hash_hex = hashlib.sha256(password.encode()).hexdigest()
            escondida.write(f"{contador}.- PASSWORD:{password}\nHASH: {hash_hex}\n____________________________________________________________________________________________"+"\n"+"\n")
            copia.write(password)
            contador += 1
    escondida.close()
    copia.close()

def menu ():
        print("¡Hola que tal! Soy Paty Darona 777, un programa\nque te ayudara a saber si tu contraseña es segura.\nA continuacion te muestro el menu, escoge ingresando el numero de opcion:")
        print("------------MENU------------")
        print("1.- Probar mi contraseña.\n2.- Consultar contaseñas.\n3.- Salir")
        respuesta = int(input("¿Que opcion vas a elegir?: "))
        return respuesta

def comparacion (opcion):
    datos = open("passwords_debiles_test.txt","r")
    historial = open("Historial.txt", "a")
    if opcion == 1:
        print("¡Muy bien! Perfecto...")
        password_usuario = input("Dime, que contraseña vamos a verificar: ")
        tiempo_inicio = time.time()
        if password_usuario in datos.read():
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es muy comun e insegura.\nPrueba poner mas mayusculas, minusculas, numeros y caracteres especiales, de manera mas variada.")
            tiempo_fin = time.time()
            tiempo_encontrar_password = tiempo_fin - tiempo_inicio
            print("Tiempo de testing de contraseña:", tiempo_encontrar_password, "segundos")
            print(f"{ tiempo_encontrar_password * 1_000_000:.2f} microsegundos")
            historial.write(f"Password: {password_usuario} -> Debil"+"\n")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            historial.close()
            if seguimiento == "Y":
                 system("cls")
                 comparacion(1)
            else:
                 print("¡Un gusto haberte ayudado! Zaz carnal ")
        elif len(password_usuario) <= 7:
             system("cls")
             print(f"Tu contraseña '{password_usuario}' es muy corta y facil de hackear, pon mas caracteres.")
             tiempo_encontrar_password = tiempo_fin - tiempo_inicio
             print("Tiempo de testing de contraseña:", tiempo_encontrar_password, "segundos")
             print(f"{ tiempo_encontrar_password * 1_000_000:.2f} microsegundos")
             historial.write(f"Password: {password_usuario} -> Normal"+"\n")
             seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
             seguimiento = seguimiento.upper()
             historial.close()
             if seguimiento == "Y":
                  system("cls")
                  comparacion(1)
             else:
                  print("¡Un gusto haberte ayudado! Zaz carnal ")
        elif len(password_usuario) > 6 and len(password_usuario) < 11:
             system("cls")
             print(f"Tu contraseña '{password_usuario}' es muy buena, pero podria ser mejor.\nPon mas caracteres.")
             tiempo_encontrar_password = tiempo_fin - tiempo_inicio
             print("Tiempo de testing de contraseña:", tiempo_encontrar_password, "segundos")
             print(f"{ tiempo_encontrar_password * 1_000_000:.2f} microsegundos")
             historial.write(f"Password: {password_usuario} -> Buena"+"\n")
             seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
             seguimiento = seguimiento.upper()
             historial.close()
             if seguimiento == "Y":
                  system("cls")
                  comparacion(1)
             else:
                  print("¡Un gusto haberte ayudado! Zaz carnal ")
        elif len(password_usuario) > 20:
             system("cls")
             print(f"Tu contraseña '{password_usuario}' es buena, pero increiblemente larga.\nPor favor, has una que sea menor a 20 caracteres.")
             tiempo_encontrar_password = tiempo_fin - tiempo_inicio
             print("Tiempo de testing de contraseña:", tiempo_encontrar_password, "segundos")
             print(f"{ tiempo_encontrar_password * 1_000_000:.2f} microsegundos")
             seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
             seguimiento = seguimiento.upper()
             if seguimiento == "Y":
                  system("cls")
                  comparacion(1)
             else:
                  print("¡Un gusto haberte ayudado! Zaz carnal ")
        else:
             system("cls")
             print(f"Tu contraseña '{password_usuario}' es excelente, la cantidad de caracteres es conciderable.")
             tiempo_encontrar_password = tiempo_fin - tiempo_inicio
             print("Tiempo de testing de contraseña:", tiempo_encontrar_password, "segundos")
             print(f"{ tiempo_encontrar_password * 1_000_000:.2f} microsegundos")
             historial.write(f"Password: {password_usuario} -> Excelente"+"\n")
             seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
             seguimiento = seguimiento.upper()
             historial.close()
             if seguimiento == "Y":
                  system("cls")
                  comparacion(1)
             else:
                  regresar = str(input("¿Quieres volver al menu?Y/N: "))
                  regresar = regresar.upper()
                  if regresar == "Y":
                       cerebro()         
        
    elif opcion == 2:
         print("Bien, aqui tienes las contraseñas:")
         proyeccion = open("Historial.txt","r")
         print(proyeccion.readlines)
         
def cerebro ():
    opcion = menu()
    system("cls")
    comparacion(opcion)

def comparacion (opcion):
    datos = open("passwords_debiles_test.txt","r")
    historial = open("Historial.txt", "a")
    if opcion == 1:
        print("¡Muy bien! Perfecto...")
        password_usuario = input("Dime, que contraseña vamos a verificar: ")
        if password_usuario in datos.read():
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es muy comun e insegura.\nPrueba poner mas mayusculas, minusculas, numeros y caracteres especiales, de manera mas variada.")
            historial.write(f"Password: {password_usuario} -> Debil"+"\n")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            historial.close()
            if seguimiento == "Y":
                system("cls")
                comparacion(1)
            else:
                regresar = str(input("¿Quieres volver al menu?Y/N: "))
                regresar = regresar.upper()
                if regresar == "Y":
                    cerebro() 
                    system("cls")
                else:
                    print("¡Un gusto haberte ayudado! Zaz carnal ")  
        elif len(password_usuario) <= 7:
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es muy corta y facil de hackear, pon mas caracteres.")
            historial.write(f"Password: {password_usuario} -> Normal"+"\n")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            historial.close()
            if seguimiento == "Y":
                system("cls")
                comparacion(1)
            else:
                regresar = str(input("¿Quieres volver al menu?Y/N: "))
                regresar = regresar.upper()
                if regresar == "Y":
                    cerebro() 
                    system("cls")
                else:
                    print("¡Un gusto haberte ayudado! Zaz carnal ")  
        elif len(password_usuario) > 6 and len(password_usuario) < 11:
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es muy buena, pero podria ser mejor.\nPon mas caracteres.")
            historial.write(f"Password: {password_usuario} -> Buena"+"\n")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            historial.close()
            if seguimiento == "Y":
                system("cls")
                comparacion(1)
            else:
                regresar = str(input("¿Quieres volver al menu?Y/N: "))
                regresar = regresar.upper()
                if regresar == "Y":
                    cerebro() 
                    system("cls")
                else:
                    print("¡Un gusto haberte ayudado! Zaz carnal ")  
        elif len(password_usuario) > 20:
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es buena, pero increiblemente larga.\nPor favor, has una que sea menor a 20 caracteres.")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            if seguimiento == "Y":
                system("cls")
                comparacion(1)
            else:
                regresar = str(input("¿Quieres volver al menu?Y/N: "))
                regresar = regresar.upper()
                if regresar == "Y":
                    cerebro()
                    system("cls") 
                else:
                    print("¡Un gusto haberte ayudado! Zaz carnal ")  
        else:
            system("cls")
            print(f"Tu contraseña '{password_usuario}' es excelente, la cantidad de caracteres es conciderable.")
            historial.write(f"Password: {password_usuario} -> Excelente"+"\n")
            seguimiento = str(input("¿Quieres probar otra contraseña?Y/N: "))
            seguimiento = seguimiento.upper()
            historial.close()
            if seguimiento == "Y":
                system("cls")
                comparacion(1)
            else:
                regresar = str(input("¿Quieres volver al menu?Y/N: "))
                regresar = regresar.upper()
                if regresar == "Y":
                    cerebro()
                    system("cls") 
                else:
                    print("¡Un gusto haberte ayudado! Zaz carnal ")         
        
    elif opcion == 2:
        print("Bien, aqui tienes las contraseñas:")
        print("--------------------------------")
        proyeccion = open("Historial.txt","r")
        for item in proyeccion:
            print(item)
        print("--------------------------------")
        regresar = str(input("¿Quieres volver al menu?Y/N: "))
        regresar = regresar.upper()
        if regresar == "Y":
            cerebro()
            system("cls") 
        else:
            print("Muy bien, hasta luego!!")
        
    else:
        print("¡Bye, te esperamos de nuevo!")
    


encryptacion()
system("cls")
cerebro()
#Puto el que lo lea (Lo digo por ti Christian)
