# ============================================================
# DESAFIO EN CLASES - Juego de Trivia por rondas con ranking
# FPY1101 - Fundamentos de Programacion
# PLANTILLA PARA EL ALUMNO
# ============================================================
#
# Completa las funciones marcadas con # TODO.
# Los comentarios "# INVESTIGA:" te dicen QUE buscar (no como hacerlo).
# El programa NO funcionara hasta que completes la logica.
# ============================================================

# INVESTIGA (1): el modulo random para elegir preguntas al azar.
#   Busca: "python modulo random", "python random sample".
#   Escribe aqui el import que necesitas para usar random.
import random

# Banco de preguntas precargado: LISTA DE DICCIONARIOS (no lo modifiques)
banco_preguntas = [
    {"pregunta": "Cual es la capital de Chile?", "respuesta": "Santiago"},
    {"pregunta": "Cuanto es 7 por 8?", "respuesta": "56"},
    {"pregunta": "Que palabra clave define una funcion en Python?", "respuesta": "def"},
    {"pregunta": "Cual es el simbolo del resto (modulo) en Python?", "respuesta": "%"},
    {"pregunta": "Que tipo de dato es 3.14?", "respuesta": "float"},
    {"pregunta": "Cuantos colores tiene el arcoiris?", "respuesta": "7"},
    {"pregunta": "Que funcion muestra texto en pantalla en Python?", "respuesta": "print"},
    {"pregunta": "Cual es el oceano que limita con Chile?", "respuesta": "Pacifico"},
]


def mostrar_pregunta(pregunta):
    print(banco_preguntas[pregunta]['pregunta'])
    pass


def normalizar(texto):
    texto = texto.lower().strip()
    return texto


def es_correcta(respuesta_usuario, respuesta_correcta):
    respuesta_usuario = normalizar(respuesta_usuario)
    respuesta_correcta = normalizar(respuesta_correcta)
    if respuesta_correcta == respuesta_usuario:
        return True
    return False

def jugar_ronda(n):
    x = random.sample(range(0,7), k=n)
    aciertos = 0
    total = 0
    total += 1
    for z in x:
        mostrar_pregunta(z)
        texto = input("Indique su respuesta: ")

        if es_correcta(texto, banco_preguntas[z]["respuesta"]):
            aciertos += 1
            print("¡Acertado!")
            continue
        print("Incorrecto...")
        continue
    print(f" Has acertado {aciertos} de un total de {total} preguntas")    
    return aciertos
    

            




def mostrar_ranking(jugadores):
    jugadores_ordenados = sorted(jugadores, key=lambda x: x["puntaje"])
    print(" === RANKING FINAL ===")
    for i, jugador in enumerate(jugadores_ordenados):
        nombre = jugador["nombre"]
        puntaje = jugador["puntaje"]
        preguntas = jugador["preguntas"]
        porcentaje = (int(puntaje)/int(preguntas))*100
        print(f"{i+1}. {nombre} - {puntaje}pts - {porcentaje: .2f}% de aciertos")



def main():
    print("=== JUEGO DE TRIVIA POR RONDAS ===")
    preguntas_por_ronda = 5

    # Lectura protegida con try/except (ya resuelto, no lo cambies)
    try:
        cantidad_jugadores = int(input("Cuantos jugadores van a jugar? "))
    except ValueError:
        print("Entrada invalida. Se asume 1 jugador.")
        cantidad_jugadores = 1

    jugadores = []
    numero = 1
    while numero <= cantidad_jugadores:
        nombre = input(f"\nNombre del jugador {numero}: ")
        # TODO: llama a jugar_ronda(...) y guarda el puntaje en una variable
        # TODO: agrega a la lista jugadores un dict con las claves
        #       'nombre', 'puntaje' y 'preguntas'
        aciertos = jugar_ronda(preguntas_por_ronda)
        jugador = {"nombre": nombre, "puntaje":aciertos, "preguntas": preguntas_por_ronda}
        jugadores.append(jugador)
        numero = numero + 1

    mostrar_ranking(jugadores)
    print("\nGracias por jugar!")


main()
