from flask import Flask, render_template

import os
import json

app = Flask(__name__)

# Cargar datos de Pokémon
def cargar_pokemones():
    with open('pokemon_data.json', encoding='utf-8') as f:
        return json.load(f)

# Ruta para mostrar todos los Pokémon
@app.route('/pokemon')
def mostrar_todos():
    pokemones = cargar_pokemones()
    return render_template('pokemon.html', pokemones=pokemones, mostrar_lista=True)

# Ruta para mostrar un Pokémon por nombre
@app.route('/pokemon/<nombre>')
def mostrar_por_nombre(nombre):
    pokemones = cargar_pokemones()
    poke = next((p for p in pokemones if p['nombre'].lower() == nombre.lower()), None)
    if poke:
        return render_template('pokemon.html', pokemon=poke, mostrar_lista=False)
    else:
        return render_template('404.html', nombre=nombre.capitalize()), 404

# Ruta para mostrar un Pokémon por número
@app.route('/pokemon/<int:id>')
def mostrar_por_id(id):
    pokemones = cargar_pokemones()
    poke = next((p for p in pokemones if p['id'] == id), None)
    if poke:
        return render_template('pokemon.html', pokemon=poke, mostrar_lista=False)
    else:
        return render_template('404.html', nombre=f'#{id}'), 404

# Ruta para mostrar los primeros N Pokémon
@app.route('/pokemon/cantidad/<int:n>')
def mostrar_cantidad(n):
    pokemones = cargar_pokemones()[:n]
    return render_template('pokemon.html', pokemones=pokemones, mostrar_lista=True)

# Ruta principal
@app.route('/')
def index():
    return render_template('pokemon.html', mostrar_lista=False)

# Error 404 personalizado
@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html', nombre=None), 404

if __name__ == '__main__':
    app.run(debug=True)
