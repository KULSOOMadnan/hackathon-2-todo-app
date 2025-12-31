# Todo App — The Evolution of Todo (Hackathon Project)

## Project Overview

This repository is a **spec-driven monorepo** built using **GitHub Spec-Kit Plus and Claude Code**.

The project demonstrates the real-world evolution of software systems:
from a simple **in-memory CLI application** to a **cloud-native, AI-powered, distributed system**.

All development is governed by **formal specifications**.  
Claude Code is responsible for generating implementation **strictly from specs**.

Manual boilerplate coding is not allowed.

---

## Project Phases (High-Level)

This project is implemented in **five sequential phases**.  
Each phase builds on the previous one and has **its own specifications**.

- **Phase I:** In-Memory Python Console Todo App  
- **Phase II:** Full-Stack Web Application  
- **Phase III:** AI-Powered Conversational Todo Agent  
- **Phase IV:** Local Kubernetes Deployment  
- **Phase V:** Advanced Cloud-Native Deployment  

⚠️ Do not implement future-phase concepts early.

---

## Spec-Kit Structure

All specifications live under `/specs` and are treated as the **single source of truth**.

/specs
/overview
project-overview.md # Overall project vision & phase breakdown

/phases
/phase-1
sp.specify.md # What to build
sp.plan.md # High-level plan
sp.tasks.md # Executable task breakdown

bash
Copy code
/phase-2
/phase-3
/phase-4
/phase-5
/specs-history
Immutable record of all finalized specs

yaml
Copy code

Rules:
- Each phase **must have its own specs**
- Specs must be approved **before implementation**
- Completed phase specs must be copied to `/specs-history`
- Never modify historical specs

---

## How to Use Specs (Mandatory Workflow)

1. **Read the spec first**
   - Example: `@specs/phases/phase-1/sp.specify.md`

2. **If unclear → refine the spec**
   - Do NOT guess requirements

3. **Generate implementation using Claude Code**
   - Implementation must strictly match the spec

4. **Iterate by updating the spec**
   - Never “patch” the code manually

Claude must refuse implementation if a valid spec does not exist.

---

## Project Structure

/src
/models # Data models & schemas
/services # Business logic
/interfaces # CLI / API / Agent interfaces (phase-dependent)
main.py # Entry point (phase-dependent)

/specs
/specs-history
README.md
CLAUDE.md

yaml
Copy code

Structure may evolve per phase, but **separation of concerns is mandatory**.

---

## Technology Stack (By Phase)

### Phase I
- Python 3.13+
- UV (package management)
- In-memory data only
- CLI-based interaction

### Phase II
- Next.js
- FastAPI
- SQLModel
- Neon Serverless Database

### Phase III
- OpenAI ChatKit
- OpenAI Agents SDK
- Official MCP SDK

### Phase IV
- Docker
- Kubernetes (Minikube)
- Helm
- kubectl-ai
- kagent

### Phase V
- Kafka
- Dapr
- DigitalOcean Kubernetes (DOKS)

⚠️ Only introduce technologies when the phase requires them.

---

## Development Rules (Strict)

- Spec-driven development only
- No manual boilerplate coding
- No feature creep outside specs
- No skipping phases
- No mixing responsibilities
- Clean, readable, explainable code

Working code without proper specs is considered **invalid**.

---

## Claude’s Role

Claude acts as:
- Software Architect
- Specification Reviewer
- Implementation Agent

Claude must:
- Enforce spec compliance
- Ask questions when specs are ambiguous
- Reject requests that bypass the spec workflow
- Maintain architectural consistency across phases

---

## Final Authority

This `CLAUDE.md` governs the **entire project**.

If any instruction conflicts with:
- Feature specs
- Phase specs
- Constitution

👉 **The stricter rule wins.**

---