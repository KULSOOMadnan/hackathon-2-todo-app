<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 2.0.0
Modified principles:
- Principle 1: "Spec-Driven Development" - Added focus on AI-native development
- Principle 2: "AI-Assisted Implementation" - New principle about Claude Code usage
- Principle 3: "Progressive Evolution" - Added emphasis on avoiding rewrites
- Principle 4: "Clear Separation" - Added governance layers
- Principle 5: "Reusable Intelligence" - Added agent skills focus
- Principle 6: "Specification Traceability" - New principle about behavior traceability

Added sections:
- Additional Constraints section with specific constraints
- Development Workflow section with process guidelines
- Role Definition section clarifying responsibilities

Removed sections: None

Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending

Follow-up TODOs: None
-->

# The Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development
Every feature in every phase must originate from an explicit written specification. Specifications are refined iteratively until correct behavior is generated. The Constitution remains stable across all phases. Each phase builds upon previous phases without violating established invariants.

### II. AI-Assisted Implementation
No manual code writing; all implementation must be generated via Claude Code. Generated code must be clean, readable, and maintainable. Progressive system evolution from simple to complex without architectural rewrites.

### III. Progressive Evolution
The system evolves cleanly across all phases. Clear separation between governance (constitution), intent (specifications), and implementation. No architectural rewrites during phase transitions.

### IV. Clear Separation
Clear separation between governance (constitution), intent (specifications), and implementation. Phase-specific details must live in phase-specific specifications. Each layer has distinct responsibilities and boundaries.

### V. Reusable Intelligence
Reusable intelligence through agent skills and subagents where applicable. Human input is limited to defining intent, reviewing outputs, and refining specifications. AI agents act as constrained implementation engines.

### VI. Specification Traceability
All system behavior is traceable to specifications. No implementation exists without an originating spec. The final system demonstrates scalable, cloud-native, AI-assisted development.

## Additional Constraints

- Manual modification of generated code is prohibited
- Over-engineering is prohibited in early phases
- Backward compatibility must be preserved unless explicitly overridden by specification
- Architectural changes must be introduced only through updated specs
- Success criteria include all system behavior being traceable to specifications

## Development Workflow

- The developer acts as a Product Architect and System Governor
- Each phase builds upon previous phases without violating established invariants
- Specifications are refined iteratively until correct behavior is generated
- Generated code must be clean, readable, and maintainable
- All implementation exists because of originating specifications

## Governance

The Constitution remains stable across all phases. All development must follow the established principles. Any deviation from these principles requires explicit constitutional amendment. The final system demonstrates scalable, cloud-native, AI-assisted development.

**Version**: 2.0.0 | **Ratified**: TODO(RATIFICATION_DATE): original adoption date unknown | **Last Amended**: 2025-12-31