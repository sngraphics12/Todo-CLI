---
description: Reusable intelligence unit for generating unique incremental task IDs.
---

## Skill Name
task_id_generation

## Purpose
To generate unique, incremental task IDs (formatted as `T###`) for use in implementation task lists, ensuring no duplication across the project and maintaining consistency with the SSD template.

## Input
- **Quantity**: How many IDs to generate (from `$ARGUMENTS`).
- **Context**: Existing `tasks.md` files in the workspace (to determine the highest current ID).

## Output
- A list of generated unique IDs (e.g., `T001`, `T002`).
- The next available ID for the session.

## Usage Instructions
1. Invoke as `/sp.task_id_generation [quantity]`.
2. The skill will automatically scan `specs/**/tasks.md` to find the last used ID.
3. If no tasks exist, it starts from `1` (`T001`).
4. It will output the requested number of unique IDs.
5. Reference this skill by name when creating or updating task lists.

## Outline
1. **Discovery**: Search for any existing `tasks.md` files using `specs/**/tasks.md`.
2. **Analysis**: Extract the highest ID using regex `T(\d{3})`.
3. **Calculation**: Increment the highest numerical value by the requested quantity.
4. **Validation**: Ensure three-digit padding (e.g., `T001`).

## PHR Creation (Mandatory)
1) Stage: tasks
2) Title: Task ID Generation Skill Execution
3) Script: `.specify/scripts/bash/create-phr.sh`
4) Metadata: Record quantity and generated range.
