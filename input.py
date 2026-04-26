def es_int(cad):
    """
    Esta funcion valida si una cadena esta compuesta solamente de numeros enteros
    """
    bandera_numero = False
    for caracter in cad: #recorre la cadena
        bandera_numero = False
        if (ord(caracter) >= 48 and ord(caracter) <= 57):#verifica si su valor entero entra en el rango marcado
            bandera_numero = True
        else:
            bandera_numero = False
            break
    return bandera_numero

def prueba_es_int():
    """
    Esta funcion prueba si la funcion es_int funciona de la manera correcta
    """
    cad = input("numero: ")
    valor = es_int(cad)
    print(valor)

def son_caracteres(cadena):
    """
    Esta funcion validad si una cadena esta solamente compuesta por letras mayusuculas y minusculas
    """
    bandera_caracter = False
    for caracter in cadena: #recorre la cadena
        bandera_caracter = False
        if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):#verifica si su valor entero entra en el rango solicitado
            bandera_caracter = True
        else:
            bandera_caracter = False
            break
    return bandera_caracter

def prueba_son_caracteres():
    """
    Esta funcion prueba si la funcion son_caracteres funciona correctamente
    """
    cadena = input("Ingrese una cadena: ")
    resultado = son_caracteres(cadena)
    print(resultado)

def es_char(cad):
    """
    Esta funcion validad si una cadena esta compuesta por una sola letra mayuscula o minuscula
    """
    bandera_caracter = False
    longitud = len(cad)#cuenta la cantidad elementos dentro de la cadena
    print(longitud)
    if longitud == 1:
        for caracter in cad:#recorre la cadena
            if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):
                bandera_caracter = True
            else:
                bandera_caracter = False
    else:
        bandera_caracter = False
    return bandera_caracter

def prueba_es_char():
    """
    Esta funcion prueba si la funcion es_char funciona de manera correcta
    """

    cad = input("Letra: ")
    resultado = es_char(cad)
    print(resultado)

def es_float(valor):
    """
    Esta funcion valida si es un numero flotante
    """

    bandera = False
    contador = 0
    contador_puntos = 0
    for caracteres in valor:#Recorre la cadena
        bandera = False
        caracter = ord(caracteres)
        if (contador == 0):#Controla que sea el primer caracter
            if (caracter < 48 or caracter > 57):
                bandera = False
                break
            else:
                bandera = True
        if (contador > 0) and ((caracter >= 48 and caracter <= 57) or (caracter == 46)):#Controla que los caracteres sean solo numeros o un .
            bandera = True
        if caracter == 46:
            contador_puntos += 1
        if contador_puntos > 1:
            bandera = False
            break

        contador += 1
    return bandera

def prueba_es_float():
    """
    Esta funcion prueba que la funcion es_float funcione correctamente
    """

    cad = input("Ingrese su numero float: ")
    resultado = es_float(cad)
    print(resultado)

def es_email(cad):
    """
    Esta funcion valida si un mail esta escrito en el orden: cadena/arroba/punto/cadena
    """

    contador = 0
    contador_arrobas = 0
    num_arroba = 0
    num_punto_final = 0
    bandera = False
    for caracteres in cad:#Recorre la cadena
        bandera = False
        caracter = ord(caracteres)
        if (contador == 0):#Controla que sea el primer caracter
            if ((caracter < 65 or caracter > 90) and (caracter < 97 or caracter > 122) and (caracter < 48 or caracter > 57)):#Solo puede ser una letra o un numero
                bandera = False
                break
            else:
                bandera = True
        if (contador > 0):
            bandera = True
        if caracter == 64:
            contador_arrobas += 1
            num_arroba = contador#Toma la posicion del caracter arroba
            bandera = True
        if caracter == 46:
            num_punto_final = contador#Toma la posicion del caracter punto
        if num_punto_final < num_arroba:#Los compara para corroborar que exista un punto despues del arroba
            bandera = False
        if num_punto_final == contador:#Los compara para corroborar que exista una cadena despues del punto
            bandera = False
        if contador_arrobas > 1:#El mail solo puede tener un arroba
            bandera = False
            break
                
 
        contador += 1
    return bandera

def prueba_es_email():
    """
    Esta funcion prueba si la funcion es_email funciona de manera correcta
    """

    cad = input("ingrese su correo(cadena/@/./cadena) :")
    prueba = es_email(cad)
    print(prueba)
            
    
            
        
        
        
        
