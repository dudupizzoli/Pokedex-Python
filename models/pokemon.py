class Pokemon:
    def __init__(self, id_pokemon, nome, tipos, sprite, sprite_shiny, movimentos=None, altura=None, peso=None, stats=None):
        self._id_pokemon = id_pokemon
        self._nome = nome
        self._tipos = tipos
        self._sprite = sprite
        self._sprite_shiny = sprite_shiny
        self._movimentos = movimentos if movimentos is not None else []
        self._altura = altura                    
        self._peso = peso                        
        self._stats = stats if stats is not None else {}

    def __str__(self):
        stats = "\n".join(f"  {nome}: {valor}" for nome, valor in self._stats.items())
        return (
            f"\n#{self._id_pokemon} - {self._nome.capitalize()}"
            f"\nTipos: {', '.join(self._tipos)}"
            f"\nAltura: {self._altura} m | Peso: {self._peso} kg"
            f"\nStats:\n{stats}"
            f"\nMovimentos: {len(self._movimentos)}"
        )