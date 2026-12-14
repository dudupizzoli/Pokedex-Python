import os
import requests
from models.pokemon import Pokemon

class PokemonAPI:

    def buscar_pokemon(pokemon):
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"

        try:
            resposta = requests.get(url)
            if resposta.status_code == 200:
                dados = resposta.json()
                pokemon_buscado = Pokemon(id_pokemon=dados["id"], nome=dados["name"], tipos=dados["types"], 
                                        sprite=dados["front_default"], sprite_shiny=dados["front_shiny"], movimentos=dados["moves"])

                return pokemon_buscado

        except requests.exceptions.RequestException as erro:
            print(f"\nNão foi possível acessar a API: {erro}")
            return None

        except ValueError as erro:
            print(f"\nA resposta da API veio em um formato inesperado: {erro}")
            return None