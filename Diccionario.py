meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD":"Emoji de risa",
            "DELULU": "Expectativas altas"
            }
print("palabras disponibles:", meme_dict.keys())
word = input("ingresa una palabra").upper()

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("no tenemos disponible esa palabra")
