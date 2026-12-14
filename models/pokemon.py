class Pokemon:
    def __init__(self, id_pokemon, nome, tipos, sprite, sprite_shiny, movimentos=None):
        self._id_pokemon = id_pokemon
        self._nome = nome
        self._tipos = tipos
        self._sprite = sprite
        self._sprite_shiny = sprite_shiny
        if movimentos == None:
            self._movimentos = []
        else:
            self._movimentos = movimentos
    
