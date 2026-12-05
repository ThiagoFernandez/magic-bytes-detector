from pathlib import Path
import argparse


tipos={
    "gif": ["474946383761", "474946383961"],
    "png": ["89504E470D0A1A0A"],
    "jpeg": ["FFD8FF"],
    "pdf": ["25504446"],
    "elf": ["7F454C46"],
    "zip": ["504B0304"],
    "exe": ["4D5A"]
}

extensiones_validas = {
    "gif": ["gif"],
    "png": ["png"],
    "jpeg": ["jpg", "jpeg"],
    "pdf": ["pdf"],
    "elf": ["elf", None],  
    "zip": ["zip"],
    "exe": ["exe"],
}

def argument_parser():
    parser = argparse.ArgumentParser(description="Extension checker")
    parser.add_argument("-r", "--ruta", required=True)
    return parser.parse_args()


def get_file(ruta):
    try:
        with open(ruta, "rb") as archivo:
            archivo_bytes = archivo.read(8)
        return archivo_bytes
    except FileNotFoundError:
        return None

def get_tipo(archivo_hex):
    for k,v in tipos.items():

        for values in v:
            
            if archivo_hex.upper().startswith(values):
                return k
    
    return "desconocido"

def get_ext(ruta):
    ext = Path(ruta).suffix
    return ext[1:] if ext else None 

def show_results(ext, archivo_hex, tipo):
    print(f"La extension del archivo: {ext}")
    print(f"EL archivo en hexadecimal: {archivo_hex}")
    print(f"El tipo de archivo: {tipo}")

def alerta(ext, tipo):
    if tipo == "desconocido":
        return

    validas = extensiones_validas.get(tipo, [])
    if ext not in validas:
        print("ALERTA")
        print(f"La extension ({ext}) no corresponde al tipo ({tipo})")

def main():
    argumentos = argument_parser()
    ruta = argumentos.ruta
    ext = get_ext(ruta)
    archivo_bytes = get_file(ruta)
    if archivo_bytes is None:
        print("Archivo no encontrado")
        return

    archivo_hex = archivo_bytes.hex()
    tipo = get_tipo(archivo_hex)
    show_results(ext, archivo_hex, tipo)
    alerta(ext, tipo)

main()
