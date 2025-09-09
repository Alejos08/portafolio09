def cargarPanel (coordenada_personaje, personaje, movimientos, objetos_restantes ):
    ancho = 46
    print("╔" + "═" * (ancho - 2) + "╗")
    print("║{:^{}}║".format("🌸 Made by Nathalia Alejos 🌸", ancho - 2))
    print("╠" + "═" * (ancho - 2) + "╣")
    print("║{:^{}}║".format("💖 CONTROL PANEL 💖", ancho - 2))
    print("╠" + "═" * (ancho - 2) + "╣")
    print(f"║ 📍 Position: ({coordenada_personaje[0]}, {coordenada_personaje[1]})".ljust(ancho - 1) + "║")
    print(f"║ 🧍 Character: {personaje}".ljust(ancho - 1) + "║")
    print(f"║ 🚶 Moves: {movimientos}".ljust(ancho - 1) + "║")
    print(f"║ 🚶 Objeto: {objetos_restantes}".ljust(ancho - 1) + "║")
    print("╚" + "═" * (ancho - 2) + "╝")
    

