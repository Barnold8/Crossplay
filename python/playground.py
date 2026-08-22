import requests
import os
import python.install as install
from typing import List

INSTALLED_PATH = "EXISTS.TRUE"
KEY = "KEY"
UID = "STEAM_ID"

def is_installed() -> bool:
    return True if os.path.exists(INSTALLED_PATH) else False

def get_contents(file_name:str) -> str:

    with open(f"{file_name}","r") as file:
        return file.read()

def check_requirements()->None:

    if not is_installed():
        install.run()
        with open(INSTALLED_PATH,"w") as file:
            file.write("") # just to create stupid file

def get_user_games(api_key:str,user:str)-> requests.Response:

    endpoint = f"https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/?key={api_key}&steamid={user}&format=json&include_appinfo=true&include_played_free_games=true"

    return requests.get(endpoint)

def get_keys(dictionary: dict)-> List[str]:

    keys = []

    for key, value in dictionary.items() :
        keys.append(key)

    return keys

def play_main() -> None:

    user_games = []

    api_key = get_contents(KEY)
    user_id = get_contents(UID)

    check_requirements()
    
    games = get_user_games(api_key,user_id).json()
    games = games['response']['games']

    for game in games:
        user_games.append(game['name'])

    for game in user_games:
        print(game)

    

