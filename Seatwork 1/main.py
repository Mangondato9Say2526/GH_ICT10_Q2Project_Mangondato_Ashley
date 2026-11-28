#Nickname Atlas
from pyscript import display, document

nicknames = {
    "Brunei": "The Abode of Peace",
    "Cambodia": "The Kingdom of Wonder",
    "Indonesia": "The Emerald of the Equator",
    "Laos": "The Land of a Million Elephants",
    "Malaysia": "Truly Asia",
    "Myanmar": "The Golden Land",
    "Philippines": "The Pearl of the Orient Seas",
    "Singapore": "The Lion City",
    "Thailand": "The Land of Smiles",
    "Timor-Leste": "The Youngest Nation in Southeast Asia",
    "Vietnam": "The Land of the Ascending Dragon"
}


def reveal_nickname(e):
    country = document.getElementById("select_country").value
    nickname = nicknames.get(country, "Country not found.")
    display("Nickname: " + nickname, target="display1")
