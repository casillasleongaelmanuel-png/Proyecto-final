import random

Objetos ={
    "items":{
        "Cricket":{
            "Pool": "Item Room",
            "Calidad": "4",
            "Puntos": +30,
            "Descripción": "OSTIA ES CRICKET :O"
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
        "Monstrous": {
            "Piso": "Sotano 2",
            "Puntos": 20,
            "Descripción": "Mostrous salta mucho y lanza un puñado de lagrimas, cuidado con sus ataques"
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
    "Sotano 1": {
        "Salas": int(3.33 * 1 + random.choice([5, 6])),
        "Boss": "Larry jr"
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

pickups  = ["JAJAJA Que tonto no te salio nada", "Corazón Rojo", "Corazón de Alma", "Corazón Negro"]
probabilidades = [50, 30, 15, 5]

isaac = {
    "rojos": 3,
    "max": 3,
    "alma": 0,
    "negros": 0,
    "puntos": 10
}

def vida_total():
    return isaac["rojos"] + isaac["alma"] + isaac["negros"]

def probabilidad_daño(puntos, base=0.60):
    return max(0.0, base - (puntos * 0.005))

def recibir_daño():
    if isaac["negros"] > 0:
        isaac["negros"] -= 1
        print("Perdiste 1 Corazón Negro.")
    elif isaac["alma"] > 0:
        isaac["alma"] -= 1
        print("Perdiste 1 Corazón de Alma.")
    elif isaac["rojos"] > 0:
        isaac["rojos"] -= 1
        print("Perdiste 1 Corazón Rojo.")

def dar_drop():
    drop = random.choices(pickups, weights=probabilidades, k=1)[0]
    if drop == "Corazón Rojo" and isaac["rojos"] < isaac["max"]:
        isaac["rojos"] += 1
    elif drop == "Corazón de Alma":
        isaac["alma"] += 1
    elif drop == "Corazón Negro":
        isaac["negros"] += 1
    print(f"Drop: {drop}")

def dar_item(pool):
    pesos_calidad = {"1": 50, "2": 35, "3": 20, "4": 5}

    disponibles = [n for n, d in Objetos["items"].items() if d["Pool"] == pool]
    if not disponibles:
        print("No hay nada más w.")
        return

    pesos = [pesos_calidad[Objetos["items"][n]["Calidad"]] for n in disponibles]

    elegido = random.choices(disponibles, weights=pesos, k=1)[0]
    datos = Objetos["items"].pop(elegido) 

    isaac["puntos"] += datos.get("Puntos", 0)
    vida = datos.get("Vida", 0)
    isaac["max"] += vida
    isaac["rojos"] += vida

    print(f"Item: {elegido} (Calidad {datos['Calidad']}) - {datos['Descripción']}")

def sala_normal():
    if random.random() < 0.85:
        print("Hay enemigos en la sala.")
        if random.random() < probabilidad_daño(isaac["puntos"], 0.60):
            recibir_daño()
        else:
            print("Los derrotaste sin recibir daño.")
        dar_drop()
    else:
        print("Sala vacía.")

print("Tu madre intento matarte por que Dios se lo ordeno, pero cuando entro a tu cuarto justo encontraste una trampilla.")
print("Ahoras estás en el sotano, avanzar por las profundidades para matarla.")

for piso, datos_piso in Pisos.items():
    if vida_total() <= 0:
        break

    total_salas = datos_piso["Salas"]
    sala_tesoro = random.randint(2, total_salas - 1)
    tesoro_tomado = False
    sala = 1

    print(f"\nPiso: {piso} ({total_salas} habitaciones)")

    while sala < total_salas and vida_total() > 0:
        print(f"\nHabitación {sala}/{total_salas}")
        print(f"Vida: Rojos {isaac['rojos']}/{isaac['max']} | Alma {isaac['alma']} | Negros {isaac['negros']}")
        accion = input("[w] Avanzar | [s] Retroceder: ").lower()

        if accion == "w":
            sala += 1
            if sala == sala_tesoro and not tesoro_tomado:
                print("Sala del Tesoro.")
                dar_item("Item Room")
                tesoro_tomado = True
            elif sala == total_salas:
                nombre_boss = datos_piso["Boss"]
                boss = Bosses["Bosses"][nombre_boss]
                print(f"\nBoss: {nombre_boss}")
                print(boss["Descripción"])

                vida_boss = boss["Puntos"]
                while vida_boss > 0 and vida_total() > 0:
                    if random.random() < probabilidad_daño(boss["Puntos"], 0.85):
                        vida_boss -= isaac["puntos"]
                        print(f"Tragate está {nombre_boss}.")
                    else:
                        print(f"{nombre_boss} Se paso tu ataque por los webos.")

                    if vida_boss > 0:
                        if random.random() < probabilidad_daño(isaac["puntos"], 0.75):
                            print(f"{nombre_boss} te dio un vergazo, nmms que miserable.")
                            recibir_daño()
                        else:
                            print(f"Te paseo te paseo {nombre_boss}.")

                if vida_total() > 0:
                    print(f"Le partiste el hocico a {nombre_boss}.")
                    if nombre_boss != "Mama":
                        dar_item("Boss Room")
            else:
                sala_normal()

        elif accion == "s":
            if sala > 1:
                sala -= 1
            else:
                print("Inicio del piso.")

if vida_total() <= 0:
    print("\nMe cago en Dios, le dejo todas mis cosas a Guppy.")
else:
    print("\nA TU CASA VIEJA DE MIERDA!.")
