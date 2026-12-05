import random
import time

FILAS = 5
COLUMNAS = 15

def create_map():
    mapa = [["." for _ in range(COLUMNAS)] for _ in range(FILAS)]
    return mapa


def random_fill(mapa, stats):
    cont = 0
    for f in range(len(mapa)):
        for c in range(len(mapa[0])):
            if random.randint(0, 1): # 0 en bits es False y 1 en bits es True
                mapa[f][c] = "█"
                cont+=1

    stats["start"] = cont
    stats["alive"] = cont

def show_stats(stats):
    print("Game Of Life current stats")
    for k,v in stats.items():
        print(f"{k}: {v}", end=" | ")
    print("")

def show_map(map):
    for f in range(len(map)):
        for c in range(len(map[0])):
            print(map[f][c], end=" ")
        print("")

def show_summary(old_map, mapa):
    print("STARTING MAP")
    show_map(old_map)
    print(f"-"*80)
    print("LAST MAP")
    show_map(mapa)

def update_stats(stats, cont_alive, cont_born, cont_killed):
    stats["iterations"]+=1
    stats["alive"]=cont_alive
    stats["killed"]=cont_killed
    stats["born"] = cont_born

def validate_posi(f,c,posi):
    fila_vecina = f+posi[0]
    columna_vecina = c+posi[1]

    if fila_vecina >FILAS-1 or fila_vecina<0:
        return False

    if columna_vecina >COLUMNAS-1 or columna_vecina <0:
        return False

    return True

def game_of_life(mapa, positions_to_see, stats):
    aux_map = create_map()
    cont_alive = 0
    cont_born = 0
    cont_killed = 0

    for f in range(len(mapa)):
        for c in range(len(mapa[0])):
            cont_neighbors = 0
            celda_actual = mapa[f][c]
            state = 0
            if celda_actual != "█":
                state = 0
            for posi in positions_to_see:
                if validate_posi(f,c,posi):
                    vecino = mapa[f+posi[0]][c+posi[1]]
                    if vecino == "█":
                        cont_neighbors+=1
                    if cont_neighbors > 3:
                        state=1
                        continue
            if cont_neighbors < 2:
                state = 1

            elif cont_neighbors == 3 and celda_actual != "█": #unico caso donde se completa
                state=2


            if state==1:
                aux_map[f][c] = "."
                if celda_actual == "█":
                    cont_killed+=1
            else:
                if state ==2:
                    aux_map[f][c] = "█"
                    cont_born+=1
                elif celda_actual == "█":
                    aux_map[f][c] = "█"
                if aux_map[f][c] == "█":
                    cont_alive +=1

    update_stats(stats, cont_alive, cont_born, cont_killed)
    if aux_map==mapa:
        return aux_map, 1
    else:
        return aux_map, 0



def start():
    stats = {
        "start": 0,
        "alive": 0,
        "iterations": 0,
        "killed": 0,
        "born": 0
    }
    positions_to_see = [
        #f - c
        [-1,-1],
        [-1,0],
        [-1,1],
        [0,-1],
        #[0,0],
        [0,1],
        [1,-1],
        [1,0],
        [1,1]
    ]
    mapa = create_map()
    random_fill(mapa, stats)
    old_map = [fila[:] for fila in mapa] # para mostrar el antes y dsp

    show_map(mapa)

    try:
        while True:
            mapa, iguales = game_of_life(mapa, positions_to_see, stats)
            print("\033[H\033[J", end="")
            show_stats(stats)
            show_map(mapa)
            time.sleep(0.1)

            if iguales == 1:
                print(f"The random generation last: {stats["iterations"]}")
    except KeyboardInterrupt as e:
        print("")


    show_summary(old_map, mapa)


start()
