import os
import logging
from flask import Flask, render_template, request, jsonify, session
from cube_solver import RubiksCube, LayerByLayerSolver
import random

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "rubiks_cube_secret_key_2025")

@app.route('/')
def index():
    """Main page with the Rubik's cube interface."""
    return render_template('index.html')

@app.route('/api/cube/state')
def get_cube_state():
    """Get the current cube state."""
    if 'cube_state' not in session:
        cube = RubiksCube()
        session['cube_state'] = cube.get_state()
    
    return jsonify({
        'state': session['cube_state'],
        'is_solved': RubiksCube.is_solved_state(session['cube_state'])
    })

@app.route('/api/cube/reset', methods=['POST'])
def reset_cube():
    """Reset the cube to solved state."""
    cube = RubiksCube()
    session['cube_state'] = cube.get_state()
    session['current_solution'] = []
    session['solution_step'] = 0
    
    return jsonify({
        'state': session['cube_state'],
        'message': 'Cube reset to solved state'
    })

@app.route('/api/cube/scramble', methods=['POST'])
def scramble_cube():
    """Scramble the cube with random moves."""
    data = request.get_json() or {}
    move_count = data.get('moves', 20)
    
    cube = RubiksCube()
    if 'cube_state' in session:
        cube.set_state(session['cube_state'])
    
    # Generate random scramble
    moves = ['U', "U'", 'D', "D'", 'R', "R'", 'L', "L'", 'F', "F'", 'B', "B'"]
    scramble_moves = []
    
    for _ in range(move_count):
        move = random.choice(moves)
        cube.execute_move(move)
        scramble_moves.append(move)
    
    session['cube_state'] = cube.get_state()
    session['current_solution'] = []
    session['solution_step'] = 0
    
    return jsonify({
        'state': session['cube_state'],
        'scramble_moves': scramble_moves,
        'message': f'Cube scrambled with {move_count} moves'
    })

@app.route('/api/cube/move', methods=['POST'])
def execute_move():
    """Execute a single move on the cube."""
    data = request.get_json()
    move = data.get('move')
    
    if not move:
        return jsonify({'error': 'Move is required'}), 400
    
    cube = RubiksCube()
    if 'cube_state' in session:
        cube.set_state(session['cube_state'])
    
    try:
        cube.execute_move(move)
        session['cube_state'] = cube.get_state()
        
        return jsonify({
            'state': session['cube_state'],
            'move': move,
            'is_solved': cube.is_solved()
        })
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/cube/solve', methods=['POST'])
def solve_cube():
    """Solve the cube using Layer-by-Layer method."""
    cube = RubiksCube()
    if 'cube_state' in session:
        cube.set_state(session['cube_state'])
    
    if cube.is_solved():
        return jsonify({
            'solution': [],
            'message': 'Cube is already solved!',
            'moves_count': 0
        })
    
    try:
        solver = LayerByLayerSolver(cube)
        solution = solver.solve()
        
        session['current_solution'] = solution
        session['solution_step'] = 0
        
        return jsonify({
            'solution': solution,
            'moves_count': len(solution),
            'message': f'Solution found in {len(solution)} moves'
        })
    except Exception as e:
        return jsonify({'error': f'Failed to solve cube: {str(e)}'}), 500

@app.route('/api/solution/step', methods=['POST'])
def execute_solution_step():
    """Execute the next step in the current solution."""
    if 'current_solution' not in session or not session['current_solution']:
        return jsonify({'error': 'No solution available'}), 400
    
    solution = session['current_solution']
    step = session.get('solution_step', 0)
    
    if step >= len(solution):
        return jsonify({'error': 'Solution already completed'}), 400
    
    move = solution[step]
    cube = RubiksCube()
    if 'cube_state' in session:
        cube.set_state(session['cube_state'])
    
    cube.execute_move(move)
    session['cube_state'] = cube.get_state()
    session['solution_step'] = step + 1
    
    return jsonify({
        'state': session['cube_state'],
        'current_move': move,
        'step': step + 1,
        'total_steps': len(solution),
        'completed': step + 1 >= len(solution),
        'is_solved': cube.is_solved()
    })

@app.route('/api/solution/reset', methods=['POST'])
def reset_solution():
    """Reset solution progress."""
    session['solution_step'] = 0
    return jsonify({'message': 'Solution progress reset'})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)