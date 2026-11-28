# Periodic Table Information Finder

from pyscript import display, document


def search_element(e):

    document.getElementById('result').innerHTML = ''

    user_input = document.getElementById('symbol').value.capitalize().strip()

    non_metals = {
        'H': {'name': 'Hydrogen', 'number': 1, 'mass': 1.008},
        'He': {'name': 'Helium', 'number': 2, 'mass': 4.0026},
        'C': {'name': 'Carbon', 'number': 6, 'mass': 12.011},
        'N': {'name': 'Nitrogen', 'number': 7, 'mass': 14.007},
        'O': {'name': 'Oxygen', 'number': 8, 'mass': 15.999},
        'F': {'name': 'Fluorine', 'number': 9, 'mass': 18.998},
        'Ne': {'name': 'Neon', 'number': 10, 'mass': 20.180},
        'P': {'name': 'Phosphorus', 'number': 15, 'mass': 30.974},
        'S': {'name': 'Sulfur', 'number': 16, 'mass': 32.06},
        'Cl': {'name': 'Chlorine', 'number': 17, 'mass': 35.45},
        'Ar': {'name': 'Argon', 'number': 18, 'mass': 39.948},
        'Se': {'name': 'Selenium', 'number': 34, 'mass': 78.971},
        'Br': {'name': 'Bromine', 'number': 35, 'mass': 79.904},
        'Kr': {'name': 'Krypton', 'number': 36, 'mass': 83.798},
        'I': {'name': 'Iodine', 'number': 53, 'mass': 126.90},
        'Xe': {'name': 'Xenon', 'number': 54, 'mass': 131.293},
        'Rn': {'name': 'Radon', 'number': 86, 'mass': 222}
    }

    element = non_metals.get(user_input)

    details = element or {
        'name': 'Element Not Found',
        'number': 'N/A',
        'mass': 'N/A'
    }

    result = document.getElementById('result')

    result.innerHTML = f"""
        <h3>Result</h3>
        <p>Symbol:{user_input or 'None'}</p><b>
        <p><b>Element:{details['name']}</p><b>
        <p><b>Atomic Number:{details['number']}</p><b>
        <p><b>Atomic Mass:{details['mass']}</p><b>
    """
