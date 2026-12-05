# magic-bytes-detector

Detector de tipo de archivo por **magic bytes**, de línea de comandos y escrito en Python. Lee los primeros bytes de un archivo, identifica qué es **de verdad** y avisa si la extensión no coincide con el contenido.

Es un reto de código del roadmap de Python para ciberseguridad, sobre análisis forense. Usa el mismo principio que el comando `file` de Unix: no le cree al nombre del archivo, mira su firma.

---

## ¿Por qué importa?

La extensión es solo parte del nombre y cualquiera la puede cambiar. Un ejecutable renombrado a `foto.png` puede pasar un filtro que solo mira el nombre. Los primeros bytes de cada formato (su **firma** o *magic number*), en cambio, delatan qué es el archivo en realidad.

---

## Features

- **Detección por firma** de 7 tipos: GIF (87a y 89a), PNG, JPEG, PDF, ELF, ZIP y EXE
- **Alerta de extensión falsa**: avisa cuando la extensión no corresponde al tipo real
- **Varias extensiones válidas por tipo**: `.jpg` y `.jpeg` para JPEG, por ejemplo
- **Binarios sin extensión**: un ELF sin extensión (como `/usr/bin/ls`) no dispara alerta
- **Lectura mínima**: lee solo 8 bytes, la firma más larga (PNG), así que no carga archivos grandes en memoria
- **Muestra la firma en hex** para comprobarla a mano
- Sin dependencias externas: solo la biblioteca estándar de Python

---

## Instalación

```bash
git clone https://github.com/tu-usuario/magic-bytes-detector.git
cd magic-bytes-detector
python main.py -r <ruta-al-archivo>
```

---

## Uso

```bash
python main.py -r <ruta>
python main.py --ruta <ruta>
```

### Ejemplo: archivo legítimo

```
$ python main.py -r ~/Downloads/foto.jpg
La extension del archivo: jpg
EL archivo en hexadecimal: ffd8ffe000104a46
El tipo de archivo: jpeg
```

### Ejemplo: ejecutable disfrazado de imagen

```
$ cp /usr/bin/ls trampa.png
$ python main.py -r trampa.png
La extension del archivo: png
EL archivo en hexadecimal: 7f454c4602010100
El tipo de archivo: elf
ALERTA
La extension (png) no corresponde al tipo (elf)
```

---

## Firmas soportadas

| Tipo | Firma (hex) | En ASCII | Extensiones válidas |
|---|---|---|---|
| PNG | `89 50 4E 47 0D 0A 1A 0A` | `\x89PNG\r\n\x1a\n` | `png` |
| GIF | `47 49 46 38 37 61` / `47 49 46 38 39 61` | `GIF87a` / `GIF89a` | `gif` |
| JPEG | `FF D8 FF` | — | `jpg`, `jpeg` |
| PDF | `25 50 44 46` | `%PDF` | `pdf` |
| ELF | `7F 45 4C 46` | `\x7fELF` | `elf`, sin extensión |
| ZIP | `50 4B 03 04` | `PK\x03\x04` | `zip` |
| EXE | `4D 5A` | `MZ` | `exe` |

---

## Cómo funciona

1. Abre el archivo en modo binario (`"rb"`) y lee los primeros 8 bytes.
2. Los pasa a hex y los compara **desde el principio** (`startswith`) contra cada firma.
   Si buscara la firma en cualquier posición, podría matchear corrida medio byte: los bytes `04 D5 A0` dan `"04d5a0"`, que contiene `"4d5a"` (EXE).
3. Saca la extensión con `pathlib.Path.suffix`, que toma el último punto del nombre del archivo y no de las carpetas.
4. Si el tipo es conocido y la extensión no está entre las válidas para ese tipo, muestra la alerta. Si el tipo es desconocido, no alerta: no se puede decir que mienta.

---

## Limitaciones conocidas

- Las extensiones distinguen mayúsculas: `FOTO.PNG` hoy da una falsa alarma.
- `.docx`, `.xlsx`, `.jar` y `.apk` son ZIP por dentro, así que se detectan como `zip` y disparan alerta.
- `MZ` (EXE) tiene solo 2 bytes y puede aparecer por casualidad al inicio de otros archivos.
