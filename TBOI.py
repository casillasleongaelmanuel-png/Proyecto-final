import random

Objetos ={
    "items":{
        "Cricket":{ #Este es el nombre del item 
            "Pool": "Item Room", #La pool de donde se encuentra
            "Calidad": "4", #Su calidad
            "Puntos": +30, #Los puntos que son la simplificación de las stats
            "Descripción": "OSTIA ES CRICKET :O" #Una breve descripción del item 
            },
        "Dr. Fetus":{
            "Pool": "Item Room",
            "Calidad": "4",
            "Puntos": +40,
            "Descripción": "BOMBAS, BOMBAS, BOMAS!"
            },
        "Epic Fetus":{
            "Pool": "Item Room",
            "Calidad": "4",
            "Puntos": +60,
            "Descripción": "SMB REFERENCE"
            },
        "C section":{
            "Pool": "Item Room",
            "Calidad": "4",
            "Puntos": +80,
            "Descripción": "Disparo fetos"
            },
        "Mega Mush":{
            "Pool": "Item Room",
            "Calidad": "4",
            "Puntos": +1000,
            "Descripción": "Ahora soy un niño grande"
            },
        "Blood of the Martyr":{
            "Pool": "Item Room",
            "Calidad": "3",
            "Puntos": +10,
            "Descripción": "Más daño"
            },
        "The Inner Eye":{
            "Pool": "Item Room",
            "Calidad": "3",
            "Puntos": +15,
            "Descripción": "Disparo triple"
            },
        "Mutant Spider":{
            "Pool": "Item Room",
            "Calidad": "3",
            "Puntos": +20,
            "Descripción": "Disparo cuádruple"
            },
        "Desayuno":{
            "Pool": "Boss Room",
            "Calidad": "1",
            "Vida": +1,
            "Descripción": "La primera comida del día"
        },
        "Carne":{
            "Pool": "Boss Room",
            "Calidad": "2",
            "Puntos": +10,
            "Vida": +1,
            "Descripción": "Vida y daño"
        },
        "Cena":{
            "Pool": "Boss Room",
            "Calidad": "1",
            "Vida": +1,
            "Descripción": "La última comida del día"
        },
        "Almuerzo":{
            "Pool": "Boss Room",
            "Calidad": "1",
            "Vida": +1,
            "Descripción": "La comida del medio día"
        },
        "Halo":{
            "Pool": "Boss Room",
            "Calidad": "2",
            "Puntos": +20,
            "Vida": +1,
            "Descripción": "Me siento bendecido"
        },
        "The Sad Onion":{
            "Pool": "Boss Room",
            "Calidad": "2",
            "Puntos": +15,
            "Descripción": "Hey quien puso aquí las cebollas?"
        },
    }
}

Bosses = {
    "Bosses":{
        "Monstrous": { #Nombre del jefe.
            "Piso": "Sotano 2", #El piso donde se encuentra.
            "Puntos": 20, #Sus puntos que tiene y determinan su dificultad.
            "Descripción": "Mostrous salta mucho y lanza un puñado de lagrimas, cuidado con sus ataques" #Una breve descripción del jefe.
        },
        "Larry jr": {
            "Piso": "Sotano 1",
            "Puntos": 15,
            "Descripción": "Larry jr es un gusano que se divide en varios segmentos"
        },
        "Chub": {
            "Piso": "Cueva 1",
            "Puntos": 35,
            "Descripción": "Chub es un gusano gordo que hace embestidas y genera enemigos pequeños"
        },
        "Gurdy": {
            "Piso": "Cueva 2",
            "Puntos": 40,
            "Descripción": "Gurdy es una gran masa de carne que lanza enemigos y lagrimas"
        },
        "Mama": {
            "Piso": "Profundidades 2",
            "Puntos": 65,
            "Descripción": "Mama Gurdy es una gran masa de carne que lanza enemigos y lagrimas"
        },
        "Queen": {
            "Piso": "Profundidades 1",
            "Puntos": 50,
            "Descripción": "Chub regreso con solo sus huesos, solo puedes atacarlo por su cola"
        },
    }
}

Pisos = {
    "Sotano 1": { #Nombre del piso donde te encuentras.
        "Salas": int(3.33 * 1 + random.choice([5, 6])), #Número de salas que tiene el piso, se calcula con una formula y un número aleatorio.
        "Boss": "Larry jr" #El jefe que se encuentra en el piso.
    },
    "Sotano 2": {
        "Salas": int(3.33 * 2 + random.choice([5, 6])),
        "Boss": "Monstrous"
    },
    "Cueva 1": {
        "Salas": int(3.33 * 3 + random.choice([5, 6])),
        "Boss": "Chub"
    },
    "Cueva 2": {
        "Salas": int(3.33 * 4 + random.choice([5, 6])),
        "Boss": "Gurdy"
    },
    "Profundidades 1": {
        "Salas": int(3.33 * 5 + random.choice([5, 6])),
        "Boss": "Queen"
    },
    "Profundidades 2": {
        "Salas": int(3.33 * 6 + random.choice([5, 6])),
        "Boss": "Mama"
    }
}

pickups  = ["JAJAJA Que tonto no te salio nada", "Corazón Rojo", "Corazón de Alma", "Corazón Negro"] #Los drops que puedes obtener.
probabilidades = [50, 30, 15, 5] #Su respectiva probabilidad de aparición en porcentaje.

isaac = { #El diccionario donde se encuentran las stats iniciales de Isaac.
    "rojos": 3, #Número de corazones rojos que tiene.
    "max": 3, #Número máximo de corazones que puede tener.
    "alma": 0, #Número de corazones de alma que tiene.
    "negros": 0, #Número de corazones negros que tiene.
    "puntos": 10 #Puntos iniciales de Isaac.
}

def vida_total(): #Función para calcular la vida total de Isaac.
    return isaac["rojos"] + isaac["alma"] + isaac["negros"] #Se suman los corazónes que tenga Isaac.

def probabilidad_daño(puntos, base=0.60): #Función para calcular la probabilidad de recibir daño, se basa en tus puntos con una base de .60.
    return max(0.0, base - (puntos * 0.005)) #Se asegura de que la probabilidad no sea negativa, y cuando tengas muchos puntos tecticanmente ser invencible.

def recibir_daño(): #Función para ir en orde de cual vida se quita cuando recibes daño.
    if isaac["negros"] > 0: #Primero el corazón negro (si es que tienes).
        isaac["negros"] -= 1
        print("Perdiste 1 Corazón Negro.") 
    elif isaac["alma"] > 0: #Segundo el corazón de alma (si es que tienes).
        isaac["alma"] -= 1
        print("Perdiste 1 Corazón de Alma.")
    elif isaac["rojos"] > 0: #Tercero el corazón rojo.
        isaac["rojos"] -= 1
        print("Perdiste 1 Corazón Rojo.")

def dar_drop(): #Función para ver que pickup te toco al terminar una sala.
    drop = random.choices(pickups, weights=probabilidades, k=1)[0] #Se elige un pickup al azar según sus probabilidades.
    if drop == "Corazón Rojo" and isaac["rojos"] < isaac["max"]: #Si el drop es un corazón rojo, se suma solo cuando no estas lleno.
        isaac["rojos"] += 1
    elif drop == "Corazón de Alma": #Si te toco un corazón de alma se suma.
        isaac["alma"] += 1
    elif drop == "Corazón Negro": #Si te toco un corazón negro se suma.
        isaac["negros"] += 1
    print(f"Drop: {drop}") #Se muestra el pickup que te toco.

def dar_item(pool): #Función para dar un item al jugador.
    pesos_calidad = {"1": 50, "2": 35, "3": 20, "4": 5} #Dependiendo de la calidad de este, su probabilidad.

    disponibles = [n for n, d in Objetos["items"].items() if d["Pool"] == pool] #Se filtran los items disponibles para el pool especificado.
    if not disponibles: #Si ya no hay items que dar.
        print("No hay nada más w.")
        return

    pesos = [pesos_calidad[Objetos["items"][n]["Calidad"]] for n in disponibles] #Se saca la calidad de ese item.

    elegido = random.choices(disponibles, weights=pesos, k=1)[0] #Se elige un item al azar según sus probabilidades.
    datos = Objetos["items"].pop(elegido) #Si ya salio, se elimina para que no se repita.

    isaac["puntos"] += datos.get("Puntos", 0) #Se suman las stats que te da el item.
    vida = datos.get("Vida", 0)
    isaac["max"] += vida
    isaac["rojos"] += vida

    print(f"Item: {elegido} (Calidad {datos['Calidad']}) - {datos['Descripción']}") #Se muestra el item que te toco y su descripción.

def sala_normal(): #Función general para las salas normales, donde se determina si hay enemigos o no y si recibes daño.
    if random.random() < 0.85: #Se determina si hay enemigos en la sala con una probabilidad del 85%.
        print("Hay enemigos en la sala.")
        if random.random() < probabilidad_daño(isaac["puntos"], 0.60): #Se determina si recibes daño con una probabilidad basada en tus puntos.
            recibir_daño()
        else:
            print("Los derrotaste sin recibir daño.") #Se muestra un mensaje si no recibes daño.
        dar_drop()
    else:
        print("Sala vacía.") #Se muestra un mensaje si la sala está vacía.

print("Tu madre intento matarte por que Dios se lo ordeno, pero cuando entro a tu cuarto justo encontraste una trampilla.") # Introducción del juego.
print("Ahoras estás en el sotano, avanzar por las profundidades para matarla.")

for piso, datos_piso in Pisos.items(): #El motor del juego, recorre cada piso y sus habitaciones.
    if vida_total() <= 0: #Si la vida total es menor o igual a 0, se termina el juego.
        break

    total_salas = datos_piso["Salas"] #Se obtiene el número total de habitaciones en el piso actual.
    sala_tesoro = random.randint(2, total_salas - 1) #Se genera un número aleatorio para la sala del tesoro que estará entre la segunda y la penúltima habitación.
    tesoro_tomado = False #Indica si el tesoro ha sido tomado o no.
    sala = 1 #Se inicializa la variable sala en 1, que representa la primera habitación del piso.

    print(f"\nPiso: {piso} ({total_salas} habitaciones)") #Se imprime el nombre del piso y el número total de habitaciones.

    while sala < total_salas and vida_total() > 0: #Mientras Isaac no haya llegado a la sala de Boss y tenga vida, se ejecuta el bucle.
        print(f"\nHabitación {sala}/{total_salas}") #Se imprime el número de la habitación actual y el total de habitaciones en el piso.
        print(f"Vida: Rojos {isaac['rojos']}/{isaac['max']} | Alma {isaac['alma']} | Negros {isaac['negros']}") #Se imprime la información de la vida de Isaac.
        accion = input("[w] Avanzar | [s] Retroceder: ").lower() #Controles del juego.

        if accion == "w":
            sala += 1
            if sala == sala_tesoro and not tesoro_tomado: #Si Isaac está en la sala del tesoro y el tesoro no ha sido tomado.
                print("Sala del Tesoro.") #Se muestra que estás en la sala de tesoro.
                dar_item("Item Room") #Se da un ítem aleatorio.
                tesoro_tomado = True
            elif sala == total_salas:
                nombre_boss = datos_piso["Boss"] #Se obtiene el nombre del boss del piso actual.
                boss = Bosses["Bosses"][nombre_boss] #Se obtiene la información del boss.
                print(f"\nBoss: {nombre_boss}") #Se imprime el nombre del boss.
                print(boss["Descripción"]) #Se imprime la descripción del boss.

                vida_boss = boss["Puntos"] #La vida del boss son sus puntos.
                while vida_boss > 0 and vida_total() > 0: #Mientras la vida del boss y la vida de Isaac sean mayores a 0, se ejecuta el bucle.
                    if random.random() < probabilidad_daño(boss["Puntos"], 0.85): #Se determina si el ataque de Isaac le hace daño al boss con una probabilidad basada en los puntos del boss.
                        vida_boss -= isaac["puntos"]
                        print(f"Tragate está {nombre_boss}.") #Se muestra un mensaje indicando que el ataque de Isaac le hizo daño al boss.
                    else:
                        print(f"{nombre_boss} Se paso tu ataque por los webos.") #Se muestra un mensaje indicando que el boss esquivó el ataque de Isaac.

                    if vida_boss > 0:
                        if random.random() < probabilidad_daño(isaac["puntos"], 0.75): #Se determina si el ataque del boss le hace daño a Isaac con una probabilidad basada en los puntos de Isaac.
                            print(f"{nombre_boss} te dio un vergazo, nmms que miserable.")
                            recibir_daño()
                        else:
                            print(f"Te paseo te paseo {nombre_boss}.") #Se muestra un mensaje indicando que Isaac esquivó el ataque del boss.

                if vida_total() > 0:
                    print(f"Le partiste el hocico a {nombre_boss}.") #Se muestra un mensaje indicando que Isaac derrotó al boss.
                    if nombre_boss != "Mama": #Si el boss no es Mama, se da un item de la sala del boss.
                        dar_item("Boss Room")
            else:
                sala_normal()

        elif accion == "s":
            if sala > 1:
                sala -= 1
            else:
                print("Inicio del piso.")

if vida_total() <= 0:
    print("\nMe cago en Dios, le dejo todas mis cosas a Guppy.") #Se muestra un mensaje indicando que Isaac murió y el juego termina.
else:
    print("\nA TU CASA VIEJA DE MIERDA!.") #Se muestra un mensaje indicando que Isaac ha completado el juego y el juego termina.
