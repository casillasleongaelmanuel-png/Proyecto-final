Hola profesor, soy el alumno Manuel Gael Casillas León alias Cricket, cuando nos explicó cómo iba a ser el proyecto final le platiqué sobre el mío y muchas gracias por las recomendaciones y por dar su aprobación. Mi proyecto es recrear de forma muy minimalista el videojuego The Binding of Isaac, solo de forma de texto sin un entorno gráfico cómo tal.
Mi programa se ejecuta de forma simple en la terminar, solo te utilizan las teclas w y s para moverte a través de las salas.
Mi proyecto utiliza una gran parte de lo que vimos en el curso.

-"import random"
Es un módulo de Python para generar números pseudoaleatorios y realizar selecciones al azar, este módulo es literal la pieza clave para mi proyecto, ya que TBOI es un roguelike que se basa en la suerte y en las probabilidades de todo, ya que siempres son runs totalmente distintas (cosa que en este caso igual no se nota tanto por los recortes de contenido).

===============================================================================================================

-"Objetos ={ ---#Este es el diccionario principal donde están los items del juego que te pueden salir durante la partida.
    "items":{
        "Cricket":{ ---#Este es el nombre del item.
            "Pool": "Item Room", ---#Está es la pool del item, en TBOI hay una gran variedad de salas y en este proyecto solo utilice dos, la del ítem y la del boss.
            "Calidad": "4", ---#En el juego hay un sistema de calidades, que van de la 0 a la 4, donde la calidad 0 es la peor y la má inutil mientras que la calidad 4 es la gran fuerte, aunque realmente el sistema de calidades están muy raros.
            "Puntos": +30, ---#En mi proyecto utilice el sistema de puntos de forma simplificada de las estadísticas del juego.
            "Descripción": "OSTIA ES CRICKET :O" ---#Hice las descripciones de una forma graciosa, pero créame, no es que en el juego sean muy diferentes a estas.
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
            "Vida": +1, ---#Hay items que te aumentan la vida maxima.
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
        }
    }
}"

===============================================================================================================

-"Bosses = { ---#En este diccionario están los bosses del juego, que se encuentran al final de cada piso
    "Bosses":{
        "Monstrous": { ---#Nombre del boss.
            "Piso": "Sotano 2", ---#En que piso esta.
            "Puntos": 20, ---#Los puntos que tienen los bosses.
            "Descripción": "Mostrous salta mucho y lanza un puñado de lagrimas, cuidado con sus ataques" ---#Una breve descripción del boss.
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
}"

===============================================================================================================

-"Pisos = { ---#Este diccionario es la información de los pisos del juego.
    "Sotano 1": { ---#La profundidad es el piso donde estás, hay 3 normale qué son cómo por así decirlo es la zona inicial.
        "Salas": int(3.33 * 1 + random.choice([5, 6])), ---#Con está fórmula se saca el número de salas por piso.
        "Boss": "Larry jr" ---#Boss del piso.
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
}"

===============================================================================================================

-"pickups  = ["JAJAJA Que tonto no te salio nada", "Corazón Rojo", "Corazón de Alma", "Corazón Negro"] ---#Lista de posibles recompensas (pickups) que pueden caer al terminar una sala
probabilidades = [50, 30, 15, 5]" ---#Probabilidad en porcentaje

===============================================================================================================

-"isaac = { ---#Este es el personaje.
    "rojos": 3, #Son el tipo de corazones.
    "max": 3, ---#Es el maximo de corazones rojos que puedes tene a menos que te salga un item que te aumenta la vida.
    "alma": 0,
    "negros": 0,
    "puntos": 10 ---#Puntos iniciales de Isaac.
}"

===============================================================================================================

-"def vida_total(): ---#Esta función es para calcular la vida máxima de nuestro personaje.
    return isaac["rojos"] + isaac["alma"] + isaac["negros"]" ---#Se suman todos los tipos de corazones que tengas.

===============================================================================================================

-"def probabilidad_daño(puntos, base=0.60): ---#Función que calcula la probabilidad de recibir daño según los puntos (Mientra más tengas, menos probabilidad de recibir hit).
    return max(0.0, base - (puntos * 0.005))" ---#Resta 0.5% por cada punto a la probabilidad base, con un mínimo de 0.0 (invencible solo cuando tengas muchos puntos o te salga Mega Mush).

===============================================================================================================

-"def recibir_daño(): ---#En esta función se resta 1 de vida a Isaac siguiendo el orden de prioridad cuando recibes un hit.
    if isaac["negros"] > 0:
        isaac["negros"] -= 1
        print("Perdiste 1 Corazón Negro.")
    elif isaac["alma"] > 0:
        isaac["alma"] -= 1
        print("Perdiste 1 Corazón de Alma.")
    elif isaac["rojos"] > 0:
        isaac["rojos"] -= 1
        print("Perdiste 1 Corazón Rojo.")"

===============================================================================================================

-"def dar_drop(): ---#Con esta funcion se elige un pickup al azar según sus probabilidades y se lo suma a Isaac.
    drop = random.choices(pickups, weights=probabilidades, k=1)[0] ---#Selecciona 1 elemento de "pickups" usando los porcentajes de "probabilidades".
    if drop == "Corazón Rojo" and isaac["rojos"] < isaac["max"]: ---#Suma el corazón correspondiente (el rojo solo si no tiene la vida roja llena).
        isaac["rojos"] += 1
    elif drop == "Corazón de Alma":
        isaac["alma"] += 1
    elif drop == "Corazón Negro":
        isaac["negros"] += 1
    print(f"Drop: {drop}")"

===============================================================================================================

-"def dar_item(pool): ---#Esta función es una de las más importantes pues se elige un ítem según la pool y la calidad.
    pesos_calidad = {"1": 50, "2": 35, "3": 20, "4": 5} ---#Mientras más alta la calidad, menor la probabilidad.

    disponibles = [n for n, d in Objetos["items"].items() if d["Pool"] == pool] ---#Filtra los ítems del pool buscado y crea una lista con sus pesos
    pesos = [pesos_calidad[Objetos["items"][n]["Calidad"]] for n in disponibles]

    elegido = random.choices(disponibles, weights=pesos, k=1)[0] ---#Selecciona 1 ítem al azar respetando las probabilidades y guarda sus datos.
    datos = Objetos["items"][elegido]

    isaac["puntos"] += datos.get("Puntos", 0) ---#Aplica los puntos y vida extra del ítem.
    vida = datos.get("Vida", 0)
    isaac["max"] += vida
    isaac["rojos"] += vida

    print(f"Item: {elegido} (Calidad {datos['Calidad']}) - {datos['Descripción']}")"

===============================================================================================================

-"def sala_normal(): ---#Está función decide si hay o no enemigos.
    if random.random() < 0.85: ---#85% de probabilidad de que haya enemigos (15% de que esté vacía).
        print("Hay enemigos en la sala.")
        if random.random() < probabilidad_daño(isaac["puntos"], 0.60): ---#Comprueba si Isaac recibe daño según sus puntos actuales.
            recibir_daño()
        else:
            print("Los derrotaste sin recibir daño.")
        dar_drop() ---#Al terminar la pelea, suelta un drop al azar.
    else:
        print("Sala vacía.")"

===============================================================================================================

-"print("Tu madre intento matarte por que Dios se lo ordeno, pero cuando entro a tu cuarto justo encontraste una trampilla.") ---#Introducción del juego.
print("Ahoras estás en el sotano, avanzar por las profundidades para matarla.")"

===============================================================================================================

-"for piso, datos_piso in Pisos.items(): ---#Recorre cada piso del diccionario 'Pisos' en orden.
    if vida_total() <= 0: ---#Si Isaac murió en el piso anterior, termina el juego.
        break

    total_salas = datos_piso["Salas"] ---#Configura el piso actual: total de salas y ubicación al azar de la Sala del Tesoro.
    sala_tesoro = random.randint(2, total_salas - 1)
    tesoro_tomado = False
    sala = 1

    print(f"\nPiso: {piso} ({total_salas} habitaciones)")

    while sala < total_salas and vida_total() > 0: ---#Bucle del piso: se repite mientras Isaac siga vivo y no haya llegado al boss.
        print(f"\nHabitación {sala}/{total_salas}")
        print(f"Vida: Rojos {isaac['rojos']}/{isaac['max']} | Alma {isaac['alma']} | Negros {isaac['negros']}")
        accion = input("[w] Avanzar | [s] Retroceder: ").lower()

        if accion == "w":
            sala += 1
            if sala == sala_tesoro and not tesoro_tomado: ---#Si entra por primera vez a la Sala del Tesoro, recibe un ítem de la Item Room.
                print("Sala del Tesoro.")
                dar_item("Item Room")
                tesoro_tomado = True
            elif sala == total_salas: ---#Si llega a la última habitación, inicia la pelea contra el boss del piso.
                nombre_boss = datos_piso["Boss"]
                boss = Bosses["Bosses"][nombre_boss]
                print(f"\nBoss: {nombre_boss}")
                print(boss["Descripción"])

                vida_boss = boss["Puntos"] ---#Combate por turnos hasta que muera el boss o Isaac.
                while vida_boss > 0 and vida_total() > 0:
                    if random.random() < probabilidad_daño(boss["Puntos"], 0.85): ---#Turno de Isaac: ataca según la probabilidad de esquiva del boss.
                        vida_boss -= isaac["puntos"]
                        print(f"Tragate está {nombre_boss}.")
                    else:
                        print(f"{nombre_boss} esquivó tu ataque.")

                    if vida_boss > 0: ---#Turno del boss (solo si sigue vivo): ataca según los puntos de Isaac.
                        if random.random() < probabilidad_daño(isaac["puntos"], 0.75):
                            print(f"{nombre_boss} te golpeó.")
                            recibir_daño()
                        else:
                            print(f"Esquivaste el ataque de {nombre_boss}.")

                if vida_total() > 0: ---# Si Isaac sobrevivió, gana la pelea y recibe un ítem (excepto contra Mama).
                    print(f"Le partiste el hocico a {nombre_boss}.")
                    if nombre_boss != "Mama":
                        dar_item("Boss Room")
            else: ---#En cualquier otra habitación, ejecuta el evento de sala normal.
                sala_normal()

        elif accion == "s": ---#Permite retroceder una habitación siempre que no esté en la entrada.
            if sala > 1:
                sala -= 1
            else:
                print("Inicio del piso.")"

===============================================================================================================

-"if vida_total() <= 0: ---#Cuanto tu vida llega 0, se acaba la run.
    print("\nMe cago en Dios, le dejo todas mis cosas a Guppy.")
else: ---#Cuanto llegas a Mama y la derrotas.
    print("\nA TU CASA VIEJA DE MIERDA!.")"

===============================================================================================================