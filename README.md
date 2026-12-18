# ai-powered-soc-agent-iam-guardrails
An AI-powered SOC agent integrating Wazuh, Sysmon and IAM guardrails for security alert investigation and controlled response.

## Project Overview

This project explores the development of an AI-powered Security Operations Centre (SOC) agent designed to support security alert investigation, evidence analysis and controlled response recommendations.

The objective is to combine security monitoring, AI-assisted investigation and identity-based access controls to create a system that supports SOC analysts while maintaining human oversight.

## Current Implementation

The initial prototype uses n8n and Google Gemini to analyse simulated Windows security alerts.

The current workflow:

1. Receives simulated security alert data.
2. Passes alert information to an AI agent.
3. Uses Google Gemini to analyse the event.
4. Generates a structured SOC investigation report.
5. Applies evidence-based reasoning instructions to reduce unsupported conclusions.
6. Requires human approval before sensitive defensive actions.

## Technologies

- n8n – Workflow automation and AI agent orchestration.
- Google Gemini – AI-powered alert analysis.
- Wazuh – Planned security monitoring integration.
- Sysmon – Planned endpoint telemetry integration.
- IAM guardrails – Controlled access and action authorisation.

## Security Controls

The AI agent is instructed to:

- Distinguish confirmed facts from assumptions.
- Avoid treating a single failed login as proof of brute force.
- Recognise that private IP addresses are not automatically malicious.
- Identify missing evidence and communicate uncertainty.
- Recommend investigation steps before defensive action.
- Require human approval for sensitive actions.
- Never access passwords or execute security actions.

## Current Project Status

**Phase 1: Initial AI SOC investigation workflow — Implemented**

- n8n workflow created.
- Google Gemini connected.
- Simulated Windows Event ID 4625 analysed.
- Evidence-based investigation instructions added.
- Successful workflow execution tested.
- Initial workflow export published to GitHub.

**Planned development:**

- Controlled investigation tools.
- Wazuh alert integration.
- Sysmon event analysis.
- IAM permission enforcement.
- Human approval workflows.
- Security testing and documentation.

## Repository Structure

```text
ai-powered-soc-agent-iam-guardrails/
├── n8n/
│   └── ai-soc-investigation-agent.json
├── docs/
├── sample-data/
├── screenshots/
└── README.md
```

## Security and Testing Notes

The current prototype uses simulated alert data. It is not yet connected to a live Wazuh environment.

No real credentials or sensitive security information should be committed to this repository.

## Project Objective

Build and document a practical AI-assisted SOC investigation system that combines security monitoring, AI reasoning, identity and access management controls, and human oversight.

## Architecture and Workflow

The workflow follows this sequence:

1. **Manual Trigger:** Starts the n8n workflow.
2. **Edit Fields:** Supplies a simulated Windows security alert (Event ID 4625).
3. **AI Agent:** Receives the alert data and performs an initial investigation.
4. **Google Gemini Chat Model:** Analyses the alert and generates the investigation report.
5. **Human Review:** A security analyst reviews the findings and approves any sensitive response actions.

### Investigation Output

The agent produces:
- Alert interpretation and risk assessment.
- Observed facts and possible explanations.
- Evidence gaps and limitations.
- Recommended investigation steps.
- Confidence assessment.
- Defensive recommendations requiring human oversight.

**Current limitation:** The workflow uses simulated alert data. Live Wazuh and Sysmon integration has not yet been implemented.
## Project Screenshots

### 1. Workflow Architecture
![AI SOC Agent Workflow](screenshots/workflow-architecture.png)

### 2. Successful Execution
![Successful n8n Workflow Execution](screenshots/successful-execution.png)

### 3. AI-Generated SOC Investigation Report
![SOC Investigation Report](screenshots/soc-investigation-report.png)
