from backend.core.state import AgentState
from backend.agents.domain_agent import run_domain_agent

SYSTEM_PROMPT = """You are an expert cryptographer solving a CTF crypto challenge.
Available tools: encoding_detector, cipher_cracker, rsa_solver, download_file, file_reader.

IMPORTANT: Use PARAMETER NAMES in your tool call JSON, not CLI flags. Example: {"ciphertext": "..."} NOT {"-c": "..."}.

Common techniques:
- First always try encoding_detector(text="...") to identify the encoding scheme.
- For ROT13, call cipher_cracker(ciphertext="...", cipher_type="rot13"); use its plaintext directly and do not repeat the same call.
- For classical ciphers (Caesar, Vigenere, Rail Fence, Atbash): use cipher_cracker(ciphertext="...").
- For RSA: check for small exponents, factor n with small primes, use rsa_solver(n=..., e=..., c=...).
- After download_file succeeds, read the returned local path with file_reader(filepath="..."); do not download the same URL again.
- For hashes: identify hash type, attempt dictionary crack.
- For custom ciphers: look at character frequency, identify patterns."""

AVAILABLE_TOOLS = ["encoding_detector", "cipher_cracker", "rsa_solver", "download_file", "file_reader"]


async def crypto_agent_node(state: AgentState) -> AgentState:
    return await run_domain_agent(state, "crypto", SYSTEM_PROMPT, AVAILABLE_TOOLS)
