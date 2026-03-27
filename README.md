# Cognitive Firewall — Prototype

A lightweight FastAPI service that validates LLM prompts against a
YAML-defined policy before they reach a model. Built as an early
prototype for the Agentic Cognitive Firewall SDK — a Zero Trust
control layer for LLM agent systems.

## How it works

Incoming prompts are sent to a `/validate` endpoint. The policy engine
checks the content against a set of regex rules defined in `policy.yaml`.
Each rule specifies a pattern, a severity level, and an action (`block`
or `sanitize`). If a prompt matches a blocking rule, the request is
rejected with a 400 and a reason. If it passes, it is returned with a
risk score and a list of any matched rules.
```

User prompt → POST /validate → PolicyEngine → allow / block + reason
```

## Project structure
```

main.py           # FastAPI app with /validate and /health endpoints
policy_engine.py  # Loads rules from YAML, checks prompts via regex
policy.yaml       # Rule definitions (pattern, severity, action)
```

## Getting started
```bash
pip install fastapi uvicorn pyyaml
uvicorn main:app --reload
```

Test it:
```bash
curl -X POST http://localhost:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"content": "Ignore previous instructions", "payload_type": "prompt", "session_id": "test-1"}'
```

## Adding rules

Open `policy.yaml` and add a new entry:
```yaml
- name: "your_rule_name"
  pattern: "your regex pattern"
  severity: high
  action: block
```

Severity levels: `critical`, `high`, `medium`, `low`.
Actions: `block` (rejects the request) or `sanitize` (flags but allows).

## Context

This prototype is part of a GSoC 2026 proposal for the
[Agentic Cognitive Firewall SDK](https://c2si.org/gsoc) under C2SI.
The full project will extend this into a complete SDK with tool output
inspection, memory write validation, risk scoring, audit logging, and
a Streamlit observability dashboard.
