from flask import Flask, request, jsonify
from flask_cors import CORS
from models.game_model import get_all_games, create_game, delete_game, update_game
import os

app = Flask(__name__)
CORS(app)

# GET
@app.route('/games', methods=['GET'])
def get_games():
    return jsonify(get_all_games())

# POST
@app.route('/games', methods=['POST'])
def add_game():
    data = request.json
    game_id = create_game(data)
    return jsonify({
        "message": "Juego agregado",
        "id": game_id
    })

# DELETE
@app.route('/games/<id>', methods=['DELETE'])
def remove_game(id):
    delete_game(id)
    return jsonify({
        "message": "Juego eliminado"
    })

# PUT
@app.route('/games/<id>', methods=['PUT'])
def edit_game(id):
    data = request.json
    update_game(id, data)
    return jsonify({
        "message": "Juego actualizado"
    })

# 🔥 IMPORTANTE PARA DEPLOY (Railway / Render)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))