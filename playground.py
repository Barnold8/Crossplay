import requests
import os
import install as install


INSTALLED_PATH = "EXISTS.TRUE"

def isinstalled() -> bool:
    return True if os.path.exists(INSTALLED_PATH) else False

def play_main() -> None:

    print(isinstalled())
    if not isinstalled():
        install.run()
        with open(INSTALLED_PATH,"w") as file:
            file.write("")
