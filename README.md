Sudoku Solver
=============

An intelligent Sudoku puzzle solver implementing both constraint satisfaction and SAT-based solving approaches. This project demonstrates advanced algorithmic techniques including backtracking search with constraint propagation and propositional logic encoding.

## Overview

This solver can tackle Sudoku puzzles of varying difficulty using two different approaches:
1. **Constraint Satisfaction Problem (CSP)** solving with backtracking and forward checking
2. **Boolean Satisfiability (SAT)** solving using CNF encoding and modern SAT solvers

## Features

- **Constraint Propagation**: Automatically reduces domains when cells have only one possible value
- **Backtracking Search**: Systematically explores possible assignments with intelligent backtracking
- **Smart Heuristics**: Uses minimum remaining values (MRV) heuristic for variable selection
- **SAT Solver Integration**: Optional encoding to CNF format for use with SAT solvers 

## Getting Started

### Quick Start (CSP Solver)
```bash
# Clone the repository
git clone https://github.com/LiamMohler/sudoku-backtracking.git
cd sudoku-backtracking

# Run tests
python main.py -t 1  # Single hard puzzle
python main.py -t 2  # 50 easy puzzles
python main.py -t 3  # 50 hard puzzles
```

### SAT Solver Setup
```bash
# Build PicoSAT
cd picosat-source
./configure.sh
make
cp picosat ../

# Test SAT-based solving
cd ..
python main.py -e -t 1  # SAT solving mode
```

## Usage & Testing

The solver can be tested with different puzzle sets using `python main.py -t <TEST_NUM>`: 
- 0: "Propagation only" test - A simple test case that can be solved without search
- 1: "Propagation and search" test - A harder test case requiring both propagation and search
- 2: 50 easy test cases 
- 3: 50 hard test cases 

The solver has a 20-second timeout per instance. For the hard test cases, it may timeout on up to 30 instances due to runtime variance based on branching methods.

## Implementation

The main solving logic is implemented in the `AI` class in `ai.py`. The solver uses:

1. **Domain initialization**: Each cell starts with all possible values (1-9)
2. **Constraint propagation**: When a cell is assigned, that value is removed from all peer cells
3. **Variable selection**: Chooses unassigned cells with the smallest remaining domain
4. **Backtracking**: When conflicts arise, returns to previous states and tries different values

## SAT Solver Integration

For advanced solving, the project includes integration with SAT solvers: 

- Encode Sudoku puzzles as CNF (Conjunctive Normal Form) formulas
- Use the included PicoSAT solver for efficient solving
- Test SAT-based solving with `python main.py -e` plus the same `-t` options

### Building PicoSAT

The PicoSAT solver source is included in the `picosat-source/` directory. To build it:

```bash
cd picosat-source
./configure.sh
make
cp picosat ../
```

The SAT-based approach often solves hard puzzles much faster than backtracking search.

## Project Structure

- `ai.py` - Main solver implementation with AI class
- `game.py` - Sudoku game logic and constraint definitions  
- `main.py` - Test runner and command-line interface
- `problems/` - Test puzzle files (easy and hard)
- `picosat-source/` - PicoSAT solver source code 

## Platform Requirements

- **Recommended**: Linux/macOS for optimal PicoSAT compilation
- **Windows**: Possible with additional setup - see [compilation guide](https://gist.github.com/ConstantineLignos/4601835) or use [Ubuntu with VirtualBox](https://ubuntu.com/tutorials/how-to-run-ubuntu-desktop-on-a-virtual-machine-using-virtualbox#1-overview)
- **Alternative**: Try [CryptoMiniSat](https://github.com/msoos/cryptominisat) for better Windows support

For more SAT solvers, check the [SAT Competition](http://www.satcompetition.org/) page. 

