# Independent Numerical Methods Study — Project Overview

## 1. Study Intent

This independent study is intended to develop the mathematical understanding and computational judgment necessary to investigate engineering and scientific problems independently. Its emphasis is on understanding how numerical solutions are constructed, why they behave as they do, and when their results can reasonably be trusted.

The repository is a working learning laboratory, not a deliverable-driven software project. Progress is measured by understanding rather than the number of scripts, chapters, or features completed.

## 2. Long-Term Direction

The study provides a foundation for increasingly independent applied modeling and computational research. The intended progression is from reproducing established mathematical results to designing original numerical experiments and eventually investigating scientific questions in separate research projects.

Initial areas of particular interest include water tank dynamics, flood impacts, fluid dynamics, groundwater flow, and contaminant transport. These interests provide direction for selecting exercises without restricting the study to civil engineering.

## 3. Learning Streams

| Stream | Role in the study | Intended outcome |
| --- | --- | --- |
| Kiusalaas | Follow the textbook's mathematical and Python-based treatment | Understand and implement numerical algorithms |
| Gilat and Subramaniam | Explore an alternative presentation and translate relevant MATLAB examples into Python | Develop flexibility in mathematical and computational reasoning |
| Mathematical review | Revisit calculus, linear algebra, and other prerequisites as needed | Understand the equations underlying numerical methods |
| Applied experiments | Investigate small physical problems independently of textbook examples | Transfer knowledge to unfamiliar problems |
| External research projects | Pursue broader scientific questions outside this repository | Develop reproducible models and communicate findings |

The two textbooks do not need to remain synchronized. Each may progress independently, with overlapping topics providing opportunities for comparison rather than mandatory duplication.

## 4. Progression Toward Independent Investigation

| Stage | Central question | Evidence of progress |
| --- | --- | --- |
| 1. Mathematical understanding | What does the equation describe? | Explain the formulation and work through a representative calculation |
| 2. Computational implementation | How can the equation be evaluated numerically? | Write and explain a working Python implementation |
| 3. Numerical investigation | How reliable is the computed result? | Compare results with a reference and investigate numerical parameters |
| 4. Applied experimentation | Can the method solve a different physical problem? | Complete a small independent applied script |
| 5. Research readiness | What scientific questions can be investigated with this method? | Identify a research question and an appropriate modeling and verification approach |

These stages are recurring learning activities rather than one-time milestones. A new numerical method may require returning to earlier stages.

## 5. Current Priorities

The initial focus is on building confidence with mathematical expressions, Python functions, and the translation of mathematical procedures into executable calculations.

- Continue introductory lessons in both textbooks at a sustainable pace.
- Review mathematical prerequisites when a lesson exposes a gap in understanding.
- Develop confidence in independently writing and explaining scientific Python functions.
- Begin small applied experiments when the relevant numerical concepts are understood.
- Record useful observations, unresolved questions, and lessons learned.

There is no requirement to complete either textbook before beginning applied work.

## 6. Role of Applied Scripts

Applied scripts serve as a bridge between textbook exercises and independent research. Each should ordinarily address one clearly defined question, such as estimating a tank drawdown rate, determining a pipe friction factor, or calculating cumulative flow from a hydrograph.

An applied script is successful when its mathematical formulation is understood, its numerical result can be interpreted, and its limitations are recognized. A reference comparison should be included when practical.

Keep these experiments small. A single script, a few documented inputs, and an appropriate numerical comparison are often sufficient. Larger investigations involving multiple coupled processes, substantial datasets, formal model validation, or sustained research questions belong in separate project repositories.

## 7. Assessing Learning Progress

Periodically consider whether the following statements can be supported by actual work:

- [ ] I can explain the mathematical problem without relying entirely on source code.
- [ ] I can identify the assumptions behind the numerical method.
- [ ] I can implement the essential computational procedure independently.
- [ ] I can explain the meaning of the calculated result.
- [ ] I can distinguish a successful program execution from a trustworthy numerical result.
- [ ] I can investigate unexpected results and identify possible sources of error.
- [ ] I can adapt the method to a problem that was not presented in the textbook.
- [ ] I can identify where the method may be useful in a broader research investigation.

These are reflection prompts, not mandatory acceptance criteria for every introductory exercise.

## 8. Study Boundaries

The study should remain manageable alongside professional responsibilities and other personal research interests. Avoid introducing architecture, automation, testing infrastructure, or documentation solely to make the repository appear more complete.

External assistance may be used to clarify mathematics, review reasoning, troubleshoot implementations, and verify results. Independent implementation remains central to the learning process.

The repository does not establish professional validation of engineering models or imply that exploratory results are suitable for design or safety-critical decisions.

## 9. Relationship to Other Repository Documents

| Document | Responsibility |
| --- | --- |
| `README.md` | Public repository description, references, technical scope, and standards |
| `docs/00_overview/01_project_overview.md` | Study intent, direction, priorities, and indicators of learning progress |
| `docs/01_architecture/numerical_methods_development_roadmap.md` | Repository organization, proposed applied scripts, and incremental development |
| `docs/02_research/` | Research references, investigation notes, and emerging scientific questions |

## 10. Guiding Principle

The ultimate objective is not to finish two textbooks or accumulate a collection of numerical algorithms. It is to develop the ability to formulate a scientific problem, select a suitable computational method, investigate the reliability of its results, and communicate what those results mean.

Understanding takes precedence over completion. Curiosity should guide the study, and applied investigations should grow naturally from the mathematics being learned.
