from zyndai_agent.ed25519_identity import load_keypair
from zyndai_agent.dns_registry import DNSRegistryClient
import os

dev_kp = load_keypair(os.path.expanduser("~/.zynd/developer.json"))
client = DNSRegistryClient("https://zns01.zynd.ai")
result = client.register_developer(dev_kp)
print(result)