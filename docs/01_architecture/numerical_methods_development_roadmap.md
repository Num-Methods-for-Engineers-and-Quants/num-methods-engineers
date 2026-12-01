# Numerical Methods — Repository Development Roadmap

## 1. Purpose

This repository is a personal computational learning laboratory for studying numerical methods, developing mathematical understanding, and preparing for applied modeling and scientific research.

The repository combines two textbooks:

- Jaan Kiusalaas — *Numerical Methods in Engineering with Python 3*.
- Amos Gilat and Vish Subramaniam — *Numerical Methods for Engineers and Scientists*.

The objective is to understand numerical methods, implement them in Python, verify their accuracy, and apply them to small engineering and scientific problems. It is not intended to become a production software package or a collection of full-scale research projects.

## 2. Target Repository Structure

The following is a target structure, not a requirement to create every directory immediately. Existing textbook directories should remain organized by chapter and section.

```text
num_methods_engineers/
├── docs/
│   ├── 00_overview/
│   ├── 01_architecture/
│   │   └── numerical_methods_development_roadmap.md
│   └── 02_research/
├── src/
│   └── num_methods_engineers/
│       ├── _template/
│       ├── gilat/
│       │   └── chap_01_intro/
│       │       └── sec_01_04_quadratic_roots.py
│       ├── kiusalaas/
│       │   └── chap_01_intro/
│       │       ├── 1_2_core_python/
│       │       └── 1_3_functions_modules/
│       ├── applied/
│       │   ├── root_finding/
│       │   ├── differentiation/
│       │   ├── integration/
│       │   ├── linear_systems/
│       │   ├── interpolation/
│       │   ├── ode/
│       │   └── pde/
│       └── __init__.py
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

The example Gilat filename reflects a proposed naming convention. The existing `main.py` is omitted from the target because a central entry point is optional for independent scripts. Existing files need not be renamed or removed immediately.

## 3. Directory Responsibilities

| Directory | Responsibility |
| --- | --- |
| `gilat/` | Textbook lessons, worked examples, and exercises organized by chapter and section. |
| `kiusalaas/` | Textbook lessons, numerical algorithms, and exercises organized by chapter and section. |
| `applied/` | Independent, small-scale applications organized by numerical method rather than textbook. |
| `_template/` | Reusable scientific Python script templates. |
| `docs/00_overview/` | Learning objectives, scope, and general references. |
| `docs/01_architecture/` | Repository organization and development guidance. |
| `docs/02_research/` | Mathematical notes, research references, and supporting investigations. |

## 4. Learning Workflow

1. Study the mathematical theory and governing equations.
2. Work through the relevant textbook examples.
3. Implement the numerical method in Python using Spyder.
4. Verify the implementation against an analytical or independently calculated reference solution.
5. Apply the method to a small engineering or scientific problem.
6. Record observations, limitations, and numerical accuracy.
7. Transfer relevant knowledge to larger applied modeling or research projects when appropriate.

The two textbooks are complementary resources. There is no requirement to complete matching chapters simultaneously or duplicate every exercise.

## 5. Applied Script Roadmap

These are candidate investigations, not mandatory assignments. Create directories and scripts as the corresponding methods are studied.

| Numerical method | Suggested script | Application | Verification approach |
| --- | --- | --- | --- |
| Root finding | `normal_depth.py` | Solve Manning's equation for normal depth. | Check discharge residual. |
| Root finding | `colebrook_equation.py` | Calculate Darcy friction factor. | Check equation residual and compare with a reference solver. |
| Differentiation | `tank_drawdown_rate.py` | Estimate water level change. | Compare with analytical derivative. |
| Differentiation | `stream_stage_rate.py` | Estimate rate of river stage rise. | Use synthetic stage data with a known derivative. |
| Integration | `hydrograph_volume.py` | Calculate runoff volume. | Compare with an analytical synthetic hydrograph. |
| Integration | `hydrostatic_force.py` | Calculate force on a submerged surface. | Compare with the analytical force equation. |
| Interpolation | `pump_curve.py` | Estimate pump head between known data points. | Compare with withheld points or a known curve. |
| Linear systems | `steady_state_heat.py` | Solve a discretized steady-state heat problem. | Check residuals and analytical temperature profile. |
| ODE | `chlorine_decay.py` | Simulate first-order chemical decay. | Compare with exponential decay solution. |
| ODE | `falling_object.py` | Simulate motion with aerodynamic drag. | Compare with an analytical solution for the selected drag law, where available. |
| PDE | `contaminant_diffusion.py` | Simulate one-dimensional diffusion. | Compare with an analytical benchmark under matching conditions. |
| PDE | `heat_conduction.py` | Simulate transient heat transfer. | Check benchmark agreement and grid/time-step convergence. |

Use US Customary units for engineering examples where practical, with concentration in mg/L where applicable. State units explicitly and maintain dimensional consistency.

## 6. Applied Script Guidelines

Each script should generally address one problem and remain independently executable in Spyder.

- [ ] Define the problem and objective.
- [ ] Identify governing equations, assumptions, and variables with units.
- [ ] Define input parameters and initial or boundary conditions where applicable.
- [ ] Implement the numerical method.
- [ ] Calculate and display results.
- [ ] Verify results against a suitable reference or benchmark.
- [ ] Examine step-size sensitivity or convergence when relevant.
- [ ] Include a plot when it helps explain the result.
- [ ] Summarize findings and limitations in comments or a short note.

Use NumPy, SciPy, SymPy, and Matplotlib as appropriate. When studying an algorithm, implement it directly before relying exclusively on a library solver. A library solution can provide a useful independent comparison.

## 7. Repository Conventions

### Naming

Use descriptive, lowercase Python filenames with underscores. For new textbook modules, consider a convention such as `sec_01_04_quadratic_roots.py`. Names beginning with digits work when scripts are run directly but cannot be used in ordinary Python import statements. Rename existing numeric directories only if conventional imports become necessary or consistency warrants it.

### Entry point

A central `main.py` is not required for independent scientific scripts. Retain it if it serves a useful purpose; otherwise, it can be removed after confirming nothing depends on it.

### Shared numerical methods

Consider adding a `methods/` directory only when multiple scripts genuinely need the same reusable implementation. Do not extract functions or introduce architectural layers merely in anticipation of future work.

### Verification

Prioritize mathematical verification over elaborate software testing infrastructure. Use analytical comparisons, residual checks, error measurements, and convergence studies as appropriate. Add automated tests when reusable algorithms warrant them.

### Environment

Continue using the existing Python environment, uv dependency management, and Spyder workflow. Avoid adding dependencies without a clear learning or computational need.

## 8. Applied Scripts Versus Research Projects

| Characteristic | Applied script | Independent research project |
| --- | --- | --- |
| Objective | Demonstrate or investigate one numerical concept. | Investigate a broader scientific question. |
| Scope | Usually one script. | Potentially multiple modules and experiments. |
| Data | Defined inputs or small datasets. | May require substantial datasets. |
| Verification | Analytical or reference comparison. | More formal verification, validation, and uncertainty analysis as appropriate. |
| Documentation | Docstring, comments, or short notes. | Dedicated methodology, results, and research documentation. |
| Effort | Approximately 30 minutes to a few hours. | Days to months or longer. |
| Location | This repository. | Separate repository when scope warrants it. |

These are guidelines, not rigid thresholds. An applied script can become the starting point for a larger investigation.

## 9. Development Milestones

### Stage 1 — Mathematical and Python foundations

- [ ] Continue working through Gilat and Kiusalaas.
- [ ] Review calculus, linear algebra, and numerical error concepts as needed.
- [ ] Establish a consistent scientific script template.

### Stage 2 — Small applied numerical experiments

- [ ] Create `applied/` when the first independent application is ready.
- [ ] Complete an initial application for each major numerical method as it is studied.
- [ ] Develop a consistent habit of numerical verification.
- [ ] Record meaningful observations about accuracy, convergence, and limitations.

### Stage 3 — Applied modeling

- [ ] Transfer relevant methods to water tank dynamics and flood impact investigations.
- [ ] Explore additional applications in hydraulics, groundwater transport, and computational physics as interests develop.
- [ ] Maintain larger modeling projects in separate repositories.

### Stage 4 — Computational research

- [ ] Develop focused scientific questions and reproducible numerical experiments.
- [ ] Perform appropriate verification, validation, sensitivity, and uncertainty analyses.
- [ ] Document methods, results, limitations, and conclusions for potential publication on the personal scientific research website.

## 10. Guiding Principle

Build the repository around learning rather than infrastructure. Add structure when the work requires it, not simply because a future need is conceivable. Progress should be measured by mathematical understanding, numerical accuracy, and the ability to apply methods to meaningful scientific questions, rather than by the number of directories, scripts, or completed textbook chapters.
