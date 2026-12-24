meme_dict = {
    "CRINGE": "Algo que causa vergüenza ajena",
    "LOL": "Expresión de risa o diversión",
    "FOMO": "Miedo a perderse algo",
    "67": "Gesto de aprobación o saludo con la mano",
    "xd": "Expresión de risa o diversión, similar a 'LOL'",
    ":v": "Emoticono que representa una cara sonriente con la boca abierta y los ojos cerrados, a menudo usado para expresar diversión o sarcasmo",
}

while True:
    word = input("\nIngrese una palabra para buscar (o escribe SALIR para terminar): ")

    if word == "SALIR":
        print("¡Hasta pronto! 👋")
        break

    if word in meme_dict:
        print(meme_dict[word])
    else:
        print("Todavía no tenemos esta palabra... pero estamos trabajando en ella xd")
