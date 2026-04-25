def es_int(cad):
    bandera_numero = False
    for caracter in cad:
        bandera_numero = False
        if (ord(caracter) >= 48 and ord(caracter) <= 57):
            bandera_numero = True
        else:
            bandera_numero = False
            break
    return bandera_numero

def prueba_es_int():
    cad = input("numero: ")
    valor = es_int(cad)
    print(valor)

def son_caracteres(cadena):
    bandera_caracter = False
    for caracter in cadena:
        bandera_caracter = False
        if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):
            bandera_caracter = True
        else:
            bandera_caracter = False
            break
    return bandera_caracter

def prueba_son_caracteres():
    cadena = input("Ingrese una cadena: ")
    resultado = son_caracteres(cadena)
    print(resultado)

def es_char(cad):
    bandera_caracter = False
    longitud = len(cad)
    print(longitud)
    if longitud == 1:
        for caracter in cad:
            if(ord(caracter) >= 65 and ord(caracter) <= 90) or (ord(caracter) >= 97 and ord(caracter) <= 122):
                bandera_caracter = True
            else:
                bandera_caracter = False
    else:
        bandera_caracter = False
    return bandera_caracter

def prueba_es_char():
    cad = input("Letra: ")
    resultado = es_char(cad)
    print(resultado)

def es_float(valor):
    bandera = False
    contador = 0
    contador_puntos = 0
    for caracteres in valor:
        bandera = False
        caracter = ord(caracteres)
        if (contador == 0):
            if (caracter < 48 or caracter > 57):
                bandera = False
                break
            else:
                bandera = True
        if (contador > 0) and ((caracter >= 48 and caracter <= 57) or (caracter == 46)):
            bandera = True
        if caracter == 46:
            contador_puntos += 1
        if contador_puntos > 1:
            bandera = False
            break

        contador += 1
    return bandera

def prueba_es_float():
    cad = input("Ingrese su numero float: ")
    resultado = es_float(cad)
    print(resultado)

def es_email(cad):
    contador = 0
    contador_arrobas = 0
    num_arroba = 0
    num_punto_final = 0
    bandera = False
    for caracteres in cad:
        bandera = False
        caracter = ord(caracteres)
        if (contador == 0):
            if ((caracter < 65 or caracter > 90) and (caracter < 97 or caracter > 122) and (caracter < 48 or caracter > 57)):
                bandera = False
                break
            else:
                bandera = True
        if (contador > 0):
            bandera = True
        if caracter == 64:
            contador_arrobas += 1
            num_arroba = contador
            bandera = True
        if caracter == 46:
            num_punto_final = contador
        if num_punto_final < num_arroba:
            bandera = False
        if num_punto_final == contador:
            bandera = False
        if contador_arrobas > 1:
            bandera = False
            break
                
 
        contador += 1
    return bandera

def prueba_es_email():
    cad = input("ingrese su correo(cadena/@/./cadena) :")
    prueba = es_email(cad)
    print(prueba)
            
    
            
        
        
        
        
