from rembg import remove
from PIL import Image

def quitar_fondo(input_path: str, output_path: str):
    inp = Image.open(input_path)

    output = remove(inp)

    output.save(output_path)
    print(f"Proceso terminado. Imagen guardada como: {output_path}")

if __name__ == "__main__":
    # Nombre del archivo de entrada (la imagen original)
    input_path = "image.png"          

    # Nombre del archivo de salida (resultado sin fondo)
    output_path = "sin_fondo.png"

    quitar_fondo(input_path, output_path)
