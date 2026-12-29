
# Project Architecture

## 1. Overview

AI Career & SkillForge is a modular, local-first AI career
development platform.

## 2. Architecture Layers

### Frontend
React + Vite

Responsibilities:
- User interface
- Dashboard
- Learning modules
- Career tools

### Backend
Python + FastAPI

Responsibilities:
- REST APIs
- Business logic
- Authentication
- Learning engine
- AI integration

### Database
MySQL + SQLAlchemy

Responsibilities:
- User profiles
- Skills
- Learning progress
- Coding challenges
- Project records
- Resume information

### AI Layer
Ollama + Qwen3

Responsibilities:
- AI tutoring
- Code feedback
- Challenge generation
- Writing assistance

## 3. Local Services

Frontend: localhost:5173
Backend: localhost:8000
Ollama: localhost:11434
PostgreSQL: localhost:5432

## 4. Architecture Principles

- Separation of concerns
- Modular services
- Environment-based configuration
- Local-first AI
- Testable backend
- Secure database access

## 5. Development Roadmap

Phase 1: Foundation
Phase 2: Authentication and User Profile
Phase 3: Skill Practice Engine
Phase 4: AI Integration
Phase 5: GitHub Portfolio
Phase 6: LinkedIn Content Studio
Phase 7: Resume Builder
Phase 8: Testing and Deployment
