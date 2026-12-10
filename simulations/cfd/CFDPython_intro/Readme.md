# Computational Fluid Dynamics with Python

## From Finite Differences to Navier–Stokes Equations

### Project Overview

This project documents my study and implementation of fundamental computational fluid dynamics (CFD) methods in Python, based on the open-source course *CFD Python: 12 Steps to Navier–Stokes* developed by Lorena A. Barba and collaborators.

The objective is to develop a systematic understanding of numerical discretization, fluid dynamics, pressure–velocity coupling, and scientific programming through the step-by-step implementation of numerical solvers.

### Course Contents

| Step | Topic                                | Status    |
| ---- | ------------------------------------ | --------- |
| 1    | One-Dimensional Linear Convection    | Completed |
| 2    | One-Dimensional Nonlinear Convection | Completed |
| 3    | One-Dimensional Diffusion            | Completed |
| 4    | One-Dimensional Burgers' Equation    | Completed |
| 5    | Two-Dimensional Linear Convection    | Completed |
| 6    | Two-Dimensional Nonlinear Convection | Completed |
| 7    | Two-Dimensional Diffusion            | Completed |
| 8    | Two-Dimensional Burgers' Equation    | Completed |
| 9    | Laplace Equation                     | Completed |
| 10   | Poisson Equation                     | Completed |
| 11   | Lid-Driven Cavity Flow               | Completed |
| 12   | Channel Flow                         | Completed |

### Numerical Methods

- Finite Difference Method (FDM)
- Forward and backward differences
- Central difference schemes
- Taylor series expansion
- Explicit time integration
- Jacobi iterative method
- Pressure Poisson equation
- Pressure–velocity coupling
- Periodic boundary conditions
- Residual-based convergence control

### Personal Extensions

In addition to reproducing the original course examples, I explored the following extensions:

- Mathematical derivation of finite difference schemes.
- Symbolic manipulation and discretization using SymPy.
- Vectorized numerical computations using NumPy.
- Residual-based stopping criteria for the pressure Poisson solver.
- Revised periodic boundary indexing for grids with duplicated endpoints.
- Visualization of pressure fields, velocity vectors, and streamlines.
- Detailed mathematical and programming notes.

### Software and Tools

- Python
- NumPy
- SymPy
- Matplotlib
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub

### Project Structure

- `Step_*.ipynb` — Personal implementations, derivations, numerical experiments, and study notes.
- `figures/` — Images, SVG diagrams, draw.io sources, and notebook helper modules referenced by the notebooks.
- `.gitignore` — Keeps the local environment, caches, bytecode, and editor temporary files out of Git.

The original downloaded course repository remains local under `materials/` and is not part of this published case. This directory contains the learner's work and the supporting files required by the notebooks.

### Future Work

- Numerical verification against analytical solutions.
- Grid and time-step convergence studies.
- Improved convergence monitoring.
- Modularization of numerical solvers.
- Further study of the Finite Volume Method and OpenFOAM.

### Acknowledgements and References

This project is based on:

Barba, L. A., & Forsyth, G. F. (2018). CFD Python: the 12 steps to Navier-Stokes equations. *Journal of Open Source Education*, 1(9), 21.

https://doi.org/10.21105/jose.00021

Original course repository:

https://github.com/barbagroup/CFDPython

The original course materials and code retain their respective CC BY 4.0 and BSD-3-Clause licensing requirements. Personal modifications are documented separately.

