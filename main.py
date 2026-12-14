from models.usuario import Usuario
from models.pokemon import Pokemon
from dao.usuario_dao import UsuarioDAO
from services.pokemon_api import PokemonAPI

pokemon_api = PokemonAPI()

opcao = 0
while opcao != 2:
    print("\n===== Menu Pokedex =====")
    print("1 - Consultar Pokémon") 
    print("2 - Sair")
    try:
        opcao = int(input("Digite o número da opção que você deseja: "))
    except ValueError:
        print("Opção inválida. Digite apenas números.")
        continue

    match opcao:
        case 1:
            pokemon_buscado = input("Digite o nome ou o número da pokedex do Pokémon que você deseja buscar: ").strip().lower()
            pokemon = pokemon_api.buscar_pokemon(pokemon_buscado)
            print(pokemon)
        
        case 2:
            print("Encerrando sistema...")
            break
        
        case _:
            print("Opção inválida. Digite uma opção válida do menu.")