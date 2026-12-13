# Architecture

The project is organized around the three components in the UML diagrams:

| Package | Responsibility |
| --- | --- |
| [`dto/`](../dto/) | Problem inputs, tableau, adapter, and solution data containers. |
| [`logical/`](../logical/) | Solver strategy abstractions and simplex/graphical algorithms. |
| [`view/`](../view/) | PySide6 input and result views. |
| [`services/`](../services/) | Application-level solver selection and orchestration. |
| [`tests/`](../tests/) | Automated tests. |

Python modules and functions use `snake_case`; classes use the Python `PascalCase`
convention.

## Component diagrams

### DTO component

`ObjectiveFunction`, `Constraint`, and `Tableau` represent problem data.
`Adapter` builds the simplex tableau, and the solution container subclasses carry
results for the simplex and graphical methods.

![DTO component diagram](./img/dto_component.png)

### Logical component

`SolverStrategy` defines the common solver contract. `SimplexStrategy` is the
abstract simplex specialization; `SimplexSolver` and `BigMSolver` provide its
implementations, alongside `GraphicalMethodSolver`.

![Logical component diagram](./img/logical_component.png)

### View component

`MainWindow` hosts the problem-entry view and method-specific result views.
`SolutionView` is the shared result-view abstraction; the graphical result view
uses `GraphView`.

![View component diagram](./img/view_component.png)

## Data flow

1. `ProblemEntryView` gathers objective-function and constraint data.
2. The DTOs model the problem; `Adapter` creates a tableau when the simplex
   method is selected.
3. `SolverService` delegates to the selected solver strategy, which returns a
   method-specific `SolutionContainer` with solution values and result metadata.
4. `ProblemEntryView` selects the corresponding result view and passes it the
   container for presentation.

Solver logic returns data containers. The
`SimplexSolutionContainer` includes tableau history for the simplex result view;
the `GraphicalSolutionContainer` carries candidate intersections for the
graphical result view.

## Sensitivity analysis

Sensitivity-analysis code is retained under `logical/sensitivity/` and
`view/sensitivity/`, but its controls are not connected to the active result
views. It is intentionally excluded from the current component diagrams and
from the list of classes omitted from the target design.