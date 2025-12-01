from movimientos import movimientos_posibles

def evaluar_estado(pos_gato, pos_raton): # evalua el estado del juego
    if pos_gato == pos_raton:  # si el gato atrapa al raton
        return 1000  # puntaje alto para el gato
    distancia = abs(pos_gato[0] - pos_raton[0]) + abs(pos_gato[1] - pos_raton[1]) #Si no, calculamos la distancia entre ellos (cuántos pasos tendría que dar el gato para llegar al ratón).
    return -distancia  # cuanto más lejos esté el ratón, el puntaje es más negativo (malo para el gato, bueno para el ratón).

def minimax(pos_gato, pos_raton, profundidad, turno_gato, filas, columnas, tablero): #empieza el cerebro del juego
    if profundidad == 0 or pos_gato == pos_raton: #Si ya no queremos pensar más (profundidad = 0) o el gato atrapó al ratón, devolvemos el puntaje.
        return evaluar_estado(pos_gato, pos_raton), pos_raton
    
    if turno_gato:  # turno del gato (maximiza)
        mejor_valor = float("-inf") #Quiero el movimiento que me dé el puntaje más grande (porque eso significa que estoy más cerca de atrapar al ratón).
        mejor_mov = pos_gato #Posición actual del gato
        for mov in movimientos_posibles(pos_gato, filas, columnas, tablero): #Prueba todos los movimientos posibles y se queda con el mejor
            valor, _ = minimax(mov, pos_raton, profundidad - 1, False, filas, columnas, tablero) #solo me importa 1 valor de las variables
            if valor > mejor_valor: #
                mejor_valor, mejor_mov = valor, mov 
        return mejor_valor, mejor_mov #devuelve 
    else:  # turno del ratón (minimiza)
        mejor_valor = float("inf") #Quiero el movimiento que le dé al gato el puntaje más pequeño
        mejor_mov = pos_raton   
        for mov in movimientos_posibles(pos_raton, filas, columnas, tablero): #Prueba todos sus movimientos y se queda con el peor para el gato
            valor, _ = minimax(pos_gato, mov, profundidad - 1, True, filas, columnas, tablero) #
            if valor < mejor_valor:
                mejor_valor, mejor_mov = valor, mov 
        return mejor_valor, mejor_mov

def mover_raton_minimax(tablero, pos_raton, pos_gato, filas, columnas, profundidad=4): #funcion para mover al raton con minimax
    _, mejor_mov = minimax(pos_gato, pos_raton, profundidad, False, filas, columnas, tablero) #Llama a minimax para pensar cuál es el mejor movimiento.
    tablero[pos_raton[0]][pos_raton[1]] = " . " #Borra al ratón de su casilla actual.
    if mejor_mov != pos_gato: # 
        tablero[mejor_mov[0]][mejor_mov[1]] = " R " #Mueve al ratón a la nueva casilla.
    return mejor_mov #devuelve la mejor posicion del raton



# Si no, calculamos la distancia entre ellos (cuántos pasos tendría que dar el gato para llegar al ratón).

# Cuanto más lejos esté el ratón, el puntaje es más negativo (malo para el gato, bueno para el ratón).