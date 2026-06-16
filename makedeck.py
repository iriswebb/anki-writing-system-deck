import csv
from pathlib import Path

import genanki

SHORT_MODEL_ID = 1796170663
LONG_MODEL_ID = 1424531278
DECK_ID = 1877297124

LBACK = Path("templates/longback.html").read_text()
LFRONT = Path("templates/longfront.html").read_text()
SBACK = Path("templates/shortback.html").read_text()
SFRONT = Path("templates/shortfront.html").read_text()
CSS = Path("./style.css").read_text()

short_model = genanki.Model(
    SHORT_MODEL_ID,
    "Short Model (No directionality or location Info)",
    fields=[
        {"name": "Script Name"},
        {"name": "ISO ident"},
        {"name": "Example Text"},
    ],
    templates=[
        {
            "name": "Card {{Example Text}}",
            "qfmt": "<h1>What script?<h1><br><h3>{{Example Text}}</h3>",
            "afmt": '{{FrontSide}}<hr id="answer"><h2>{{Script Name}}</h2>',
        },
    ],
    css=CSS,
)

long_model = genanki.Model(
    LONG_MODEL_ID,
    "Long Model (Directionality and location Info)",
    fields=[
        {"name": "Script Name"},
        {"name": "ISO ident"},
        {"name": "Example Text"},
        {"name": "Region"},
        {"name": "Script Type"},
        {"name": "Direction"},
    ],
    templates=[
        {
            "name": "Card {{Example Text}}",
            "qfmt": "<h1>What script?<h1><h2>({{Direction}}, {{Region}})<h2><br><h3>{{Example Text}}</h3>",
            "afmt": '{{FrontSide}}<hr id="answer">{{Script Name}}',
        },
    ],
    css=CSS,
)


def gendeckfrom(data):
    my_deck = genanki.Deck(DECK_ID, "Writing Scripts")
    my_deck.add_model(short_model)
    my_deck.add_model(long_model)
    for row in data:
        if len(row) == 3:
            my_deck.add_note(
                genanki.Note(
                    model=short_model,
                    # Horrible Solution
                    fields=[row[0], row[1], row[2][0:10]],
                )
            )
        else:
            my_deck.add_note(
                genanki.Note(
                    model=long_model,
                    # Horrible Solution
                    fields=[
                        row[0],
                        row[1],
                        row[2][0:10],
                        regionmap(row[5]),
                        row[6],
                        row[7],
                    ],
                )
            )
    return my_deck


def readcsvfile(filename):
    """readcsvfile: Reads a CSV file into an array"""
    return list(csv.reader(open(filename, "r")))


def regionmap(r):
    rmap = {
        "afr": "Africa",
        "nam": "North America",
        "sam": "South America",
        "cam": "Central America",
        "carib": "Caribbean",
        "eur": "Europe",
        "easia": "East Asia",
        "seasia": "Southeast Asia",
        "sasia": "South Asia",
        "casia": "Central Asia",
        "wasia": "West Asia",
        "oce": "Oceania",
    }
    return rmap[r]


def gendeck(langtable):
    """Generates a deck from the table"""


if __name__ == "__main__":
    r = readcsvfile("./script-db.csv")
    d = gendeckfrom(r)
    p = genanki.Package(d)
    p.write_to_file("output.apkg")
