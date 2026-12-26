# Data Hall MEP Routing

## Submission
- `solution.py` — standalone IFC4 generator.
- Generates `output/model.ifc` when run with the output path argument.

## Validation
- IFC schema: IFC4
- EXPRESS validation errors: 0
- Task B evaluator score: 1.0
- Gate 0: passed
- Hard clashes: 0
- Route connectivity: passed
- Rack-row coverage: 100% across all six rows
- CRAH consumers reached: 22/22
- Compliance violations: 0
- Total route length: 260601.6 mm
- Reference optimum: 260601.6 mm

## Reproduce
Run from the task directory with IfcOpenShell 0.8.4.post1 installed:

```bash
python solution.py output/model.ifc
