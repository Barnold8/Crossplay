import requests
import os
import install as install

def isinstalled() -> bool:
    True if os.path.exists("EXISTS.TRUE") else False

def play_main() -> None:

    print(isinstalled())

    if not isinstalled():
        print("asDSD")
        install.run()
