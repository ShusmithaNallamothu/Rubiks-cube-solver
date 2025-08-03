# Rubik's Cube Solver

This is a website that shows a 3D Rubik's Cube and can solve it for you.

## 🚀 How to Run

1. **Install Flask:**
   ```pip install Flask
   ```
2. **Start the app:**
   ```
   python run.py
   ```
3. **Open your browser to:** http://localhost:5000

## 🔧 What It Can Do

- 3D cube you can rotate
- Scramble or reset the cube
- Solve it in 15–40 moves
- Step-by-step guide
- Manual face controls

## 📁 Main Files

```
rubiks-cube-solver/
├── run.py              # Start the local server
├── app.py              # Flask web application
├── cube_solver.py      # Cube logic and solving algorithms
├── templates/
│   └── index.html      # Web interface
└── static/
    ├── style.css       # CSS styles and 3D rendering
    └── cube.js         # JavaScript cube controller
```

## Usage

- **Scramble**: Randomize the cube with 20 random moves
- **Reset**: Return cube to solved state
- **Solve**: Generate optimal solution using speedcubing algorithms
- **Manual Moves**: Click move buttons to rotate faces manually
- **Step Through**: Use "Next Move" to follow solution step-by-step

## Algorithm Details

The solver uses proven speedcubing techniques:
- OLL (Orientation of Last Layer)
- PLL (Permutation of Last Layer)
- F2L (First Two Layers)
- Smart pattern recognition

Solutions are typically 15-40 moves, similar to competitive speedcubing.

## Dependencies

- Python 3.8+
- Flask web framework
- Standard Python libraries (copy, random, typing)

No database or external services required - runs completely standalone.