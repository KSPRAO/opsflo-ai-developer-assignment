# Task 1 – Intelligent Maintenance Agent (Agentic AI + SQL)

## Overview
An AI-powered maintenance complaint triage system that accepts natural-language complaints, classifies them into strict issue categories (`Electrical`, `Mechanical`, `Sensor`, `Unknown`), assigns a severity priority (`Low`, `Medium`, `High`), validates structured JSON via Pydantic, and persists records to SQLite.

## Architecture
User Input -> Groq LLM Classifier (JSON Mode) -> Pydantic Schema Validation -> Structured JSON Output -> SQLite (`maintenance_complaints`)

## Setup & Run
1. Activate the virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt