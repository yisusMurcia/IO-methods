# Linear Programming Solver

A desktop application for entering and solving linear programming problems. It
provides a graphical interface for defining an objective function and
constraints, then displays the solution using one of the available methods.

## Features

- Choose to maximize or minimize an objective function.
- Add decision variables and constraints with `<=`, `>=`, or `=` relations.
- Solve two-variable problems with the graphical method.
- Solve problems with the Simplex method using Big M.
- View results in the application, including a graphical representation when
  the graphical method is selected.

## Requirements

- Python 3
- Packages listed in [`requirements.txt`](requirements.txt)

## Installation and launch

Clone the repository and move into the project directory:

```bash
git clone https://github.com/yisusMurcia/IO-methods.git
cd IO-methods
```

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the requirements and start the application:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Using the application

1. Enter the objective function coefficients and select maximize or minimize.
2. Add decision variables and constraints as needed.
3. Select the Graphical Method for a two-variable problem, or Simplex Method
   (Big M) for the Simplex solver.
4. Select **Solve** to view the result. Use **Clean problem** to reset the
   inputs.

## Documentation

- [Project architecture and data flow](doc/architecture.md)
- [UI design](doc/ui-design.md)
- [Dependency installation notes](doc/instalationOfDependencies.md)
- [Changelog](doc/CHANGELOG.md)

## Development

Run the automated tests from the project root:

```bash
python -m unittest discover -s tests
```

### Main dependencies

- [PySide6 documentation](https://doc.qt.io/qtforpython-6/)
- [NumPy documentation](https://numpy.org/doc/)
- [Matplotlib documentation](https://matplotlib.org/stable/)

## Author

[Jesús Antonio Murcia](https://github.com/yisusMurcia)
