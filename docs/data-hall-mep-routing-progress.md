# Data Hall MEP Routing — Engineering Progress

## 1. Drawing Analysis

### A-101 — Equipment Plan
- Identified six cabinet rows (A–F).
- Rack labels and equipment positions require precise coordinate extraction.
- North direction: +Y.
- Access floor tile grid: 600 mm.
- Cabinet row positions follow row centerlines.
- PDU positions and perimeter CRAH locations require verification.

### A-601 — Equipment Schedules
- Server cabinet width: 600 mm.
- Distributor cabinet width: 800 mm.
- Cabinet depths vary by row.
- Row B schedule indicates 23 cabinets and 3 in-row cooling units.
- Exact cabinet sequences and tile addresses remain to be verified.

### A-301 — Building Sections
- Finished floor elevation: 0.
- Structural slab: -900 mm.
- Ceiling soffit: +3600 mm.
- Minimum clear height: 2600 mm.
- Sprinkler deflector clearance: 460 mm.

### A-602 — Containment and Pathways
- Containment dimensions require further verification.
- Roof and door elevations need schedule confirmation.
- Pathway coordination is required.

### E-101 — Electrical
- Busway serves every cabinet row.
- Maximum busway support spacing: 1500 mm.
- Maintain 300 mm separation between telecom tray and busway.
- Maintain 900 mm PDU working clearance.
- Keep 1800 mm dedicated electrical space above each PDU clear of piping.

### M-101 — Mechanical
- Chilled-water supply and return serve all CRAH units.
- DN100 mains and DN50 branches.
- Pipe insulation: 25.4 mm.
- Avoid PDU dedicated electrical spaces.

### F-101 — Fire Protection
- 63 ceiling sprinkler heads.
- 16 in-aisle sprinkler heads.
- Maintain 460 mm clearance below sprinkler deflectors.
- Sprinkler coordination is required beneath qualifying obstructions.

## 2. Task Requirements

- Generate an IFC4 model using output/solution.py.
- Model 128 cabinets and associated building services.
- Include racks, CRAHs, PDUs, raised floor, containment, columns,
  sprinklers, cable trays, busway and chilled-water piping.
- Ensure service connectivity and clash-free routing.
- Follow the task's IFC property-set and geometry requirements.

## 3. Completed Work

- Reviewed all seven engineering drawing sheets.
- Enhanced source drawings for inspection.
- Extracted preliminary equipment schedules and MEP constraints.
- Identified important vertical clearance and coordination requirements.
- Set up the local task workspace and image-processing tools.

## 4. Pending Work

- Extract exact rack and equipment coordinates from A-101.
- Verify cabinet sequences and tile addresses from A-601.
- Extract exact PDU and CRAH locations.
- Complete containment and sprinkler coordinate extraction.
- Develop deterministic IFC4 generation script.
- Run the official task evaluator and improve the result.

## 5. Important Note

This document records preliminary drawing-analysis findings.
Unverified OCR readings and dimensions must not be treated as
final engineering coordinates.
