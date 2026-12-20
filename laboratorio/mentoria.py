import sys
from pathlib import Path

def somente_local(evento, args):
    if evento == "socket.getaddrinfo" and args[0] not in ("127.0.0.1", "localhost", None):
        raise OSError("DNS externo desativado")
    if evento == "socket.connect" and args[1] != ("127.0.0.1", 8097):
        raise OSError("Conexão fora do modelo local bloqueada")

sys.addaudithook(somente_local)
from run_agent import AIAgent

skill = Path("skills/vulnerability-analysis/SKILL.md").read_text(encoding="utf8")
entrada = Path(sys.argv[1]).read_text(encoding="utf8")
persona = Path("agent/persona.md").read_text(encoding="utf8").split("## Mentoria em segurança de aplicações")[-1]
regra = "Responda em português, com brevidade. Se o contexto estiver incompleto, faça somente uma pergunta de contexto e pare. Não dê comandos."
skill = skill + "\n" + persona + "\n" + regra
agente = AIAgent(model="qwen2.5-3b-instruct", provider="custom",
    base_url="http://127.0.0.1:8097/v1", api_key="local",
    enabled_toolsets=[], max_iterations=1, quiet_mode=True,
    skip_context_files=True, skip_memory=True, skip_background_review=True, max_tokens=480,
    ephemeral_system_prompt=skill)
resultado = agente.run_conversation(entrada)
print(resultado["final_response"])
