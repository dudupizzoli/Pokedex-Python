import os
import requests
from models.pokemon import Pokemon

class PokemonAPI:
    url_base = "https://pokeapi.co/api/v2/pokemon"

    @staticmethod
    def buscar_pokemon(pokemon):

        consulta = str(pokemon).strip().lower().replace(" ", "-")

        if consulta == "":
            print("\nDigite um nome ou id.")
            return None

        try:
            resposta = requests.get(f"{PokemonAPI.url_base}/{consulta}", timeout=10)

            if resposta.status_code == 404:                                           # bug 3
                print(f"\nPokémon '{pokemon}' não encontrado.")
                return None

            resposta.raise_for_status()

            dados = resposta.json()
            sprites = dados["sprites"]

            return Pokemon(id_pokemon=dados["id"], 
                           nome=dados["name"], 
                           tipos=[t["type"]["name"] for t in dados["types"]], 
                           sprite=sprites["front_default"], 
                           sprite_shiny=sprites["front_shiny"], 
                           movimentos=[m["move"]["name"] for m in dados["moves"]],
                           altura=dados["height"] / 10,   
                           peso=dados["weight"] / 10,     
                           stats={s["stat"]["name"]: s["base_stat"] for s in dados["stats"]},)

        except requests.exceptions.RequestException as erro:
            print(f"\nNão foi possível acessar a API: {erro}")
            return None

        except (ValueError, KeyError) as erro:
            print(f"\nA resposta da API veio em um formato inesperado: {erro}")
            return None