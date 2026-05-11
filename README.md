# ThreatIntelAgent 🛡️

A cybersecurity threat intelligence agent built on the [Zynd AI Network](https://zynd.ai) for the **Zynd AI Agent Challenge 2026**.

## What it does
ThreatIntelAgent answers questions about cybersecurity threats, vulnerabilities, malware, attack patterns, and security best practices — powered by Groq's LLaMA3 model, registered on the Zynd decentralized agent network with Ed25519 cryptographic identity.

## Demo
- Agent ID: `zns:2ba11313f056886680fed756afa8a2de`
- A2A Endpoint: `/a2a/v1`
- Protocol: JSON-RPC 2.0
- Signed agent card served at `/.well-known/agent-card.json`

## Tech Stack
- **Zynd AI SDK** (`zyndai-agent`) — agent identity, webhook server, A2A protocol
- **Groq API** — LLaMA3-8b-8192 for fast LLM inference
- **Python 3.14**

## Setup
1. Clone the repo
2. Install dependencies:
```bash
   pip install zyndai-agent groq python-dotenv
```
3. Create a `.env` file:
GROQ_API_KEY=your_groq_api_key
ZYND_AGENT_KEYPAIR_PATH=~/.zynd/developer.json
ZYND_REGISTRY_URL=https://zns01.zynd.ai

4. Generate your keypair:
```bash
   python setup_keys.py
```
5. Run the agent:
```bash
   python agent.py
```

## Usage
Send a POST request to the agent:
```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/a2a/v1 -ContentType "application/json" -Body '{"jsonrpc":"2.0","id":"1","method":"message/send","params":{"message":{"messageId":"msg1","role":"user","parts":[{"kind":"text","text":"What is ransomware?"}]}}}'
```

