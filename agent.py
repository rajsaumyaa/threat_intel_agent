from zyndai_agent.agent import AgentConfig, ZyndAIAgent
from groq import Groq
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

config = AgentConfig(
    name="ThreatIntelAgent",
    description="A cybersecurity threat intelligence agent. Ask it about vulnerabilities, malware, attack patterns, or security best practices.",
    category="security",
    tags=["cybersecurity", "threat-intel", "SOC", "security"],
    webhook_host="0.0.0.0",
    webhook_port=5000,
    registry_url=os.environ.get("ZYND_REGISTRY_URL", "https://zns01.zynd.ai"),
)

zynd_agent = ZyndAIAgent(config)

@zynd_agent.on_message
def handle_message(message):
    chat = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a cybersecurity threat intelligence expert. Provide concise, accurate information about threats, vulnerabilities, malware, attack techniques, and security best practices."},
            {"role": "user", "content": message.content}
        ]
    )
    return chat.choices[0].message.content

print("ThreatIntelAgent starting...")
zynd_agent.start()

while True:
    time.sleep(1)