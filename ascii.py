from PIL import Image
import requests
from io import BytesIO

# Fonction pour redimensionner image
def resize_image(image, new_width=80):
    width, height = image.size
    ratio = height / width / 2  # correction aspect vertical en terminal
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

# Fonction principale
def main():
    url = input("Entrez le lien de l'image : ")
    try:
        response = requests.get(url)
        image = Image.open(BytesIO(response.content)).convert("RGB")
    except Exception as e:
        print("Erreur chargement image:", e)
        return

    image = resize_image(image, new_width=80)

    # Pour chaque pixel on affiche un block coloré
    for y in range(image.height):
        line = ""
        for x in range(image.width):
            r, g, b = image.getpixel((x, y))
            # Code ANSI couleur avant le block, reset après
            line += f"\033[38;2;{r};{g};{b}m█"
        line += "\033[0m"  # reset couleur en fin de ligne
        print(line)

if __name__ == "__main__":
    main()
