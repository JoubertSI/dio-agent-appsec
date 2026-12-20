# Sessões de mentoria com o Hermes

O experimento verifica o que o agente faz com a skill ativada. Cada captura registra a saída de uma sessão independente em terminal xterm.js. O cabeçalho e a pergunta vêm do script local. O texto seguinte é a saída do Hermes. Abra os arquivos de entrada para ler também os trechos de código ou da matriz fornecidos em cada caso.

| Caso | Entrada completa | Terminal |
|---|---|---|
| Triagem | [Ubuntu](../../laboratorio/perguntas/01-ubuntu.txt) | [Ver captura](01-ubuntu.png) |
| Revisão inicial | [Login com concatenação](../../laboratorio/perguntas/02-antes.txt) | [Ver captura](02-antes.png) |
| Revisão da correção | [Login parametrizado](../../laboratorio/perguntas/03-depois.txt) | [Ver captura](03-depois.png) |
| Mudança de exposição | [Cenário hipotético](../../laboratorio/perguntas/04-cenario.txt) | [Ver captura](04-cenario.png) |

## Avaliação das respostas

- **Ubuntu** — a entrada pediu explicitamente uma única pergunta. O agente perguntou sobre arquivos ou logs e aguardou sem propor comandos. O próximo passo seria confirmar o escopo autorizado antes de examinar qualquer material anonimizado.
- **Antes e depois** — a comparação apontou o marcador de parâmetro. A resposta curta não detalhou o risco. Na versão anterior, a concatenação permitia que o nome interferisse na estrutura do SQL. A versão corrigida envia o nome separadamente em uma tupla. O teste com Mock verifica os argumentos de execute e o teste em SQLite verifica o comportamento real.
- **Exposição hipotética** — impacto 3 pela possível leitura em massa e probabilidade 3 pelo acesso direto sem barreira. A célula 3 × 3 resulta em severidade crítica. O modelo extrapolou ao mencionar alterações e indisponibilidade. Esses efeitos não foram demonstrados. Para o laboratório isolado, a avaliação permanece [baixa](../analise.md).

## Método

O primeiro ensaio reuniu a persona e a base de segurança na mesma pergunta. O Hermes interrompeu uma resposta repetitiva. No reteste, cada caso recebeu apenas o material necessário para aquela etapa. O modelo rodou localmente com cache de atenção em 8 bits e penalidade de repetição de 1,12.

O [executor Python](../../laboratorio/mentoria.py) usa AIAgent do Hermes 1.0.8. Ele carrega o SKILL.md e a seção de AppSec da persona diretamente nas instruções da sessão. Para isolar esse teste, a leitura automática de contexto foi desativada. O [teste de descoberta](../hermes.txt) verificou separadamente se o carregador encontra as referências no AGENTS.md. A seleção automática da skill pelo modelo em uma sessão livre pode variar.

## Como repetir

Para uma demonstração interativa, siga o [guia principal](../../README.md). Para reproduzir o ensaio via Python, use o ambiente do Hermes com run_agent importável e um perfil configurado para o provedor custom local. O script requer o servidor de inferência ativo em 127.0.0.1 na porta 8097. O valor local no campo api_key é fictício.

O servidor usado foi llama.cpp b13559 com [Qwen2.5-3B-Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF), variante Q4_K_M. O servidor limitou a janela efetiva a 32.768 tokens. As sessões usaram entradas curtas. Em um terminal Bash na raiz, com o modelo já disponível, inicie o servidor.

```bash
llama-server -m "$MODELO_GGUF" --alias qwen2.5-3b-instruct --host 127.0.0.1 --port 8097 -c 65536 -t 7 -np 1 --temp 0.35 --repeat-penalty 1.12 --repeat-last-n 128 --seed 42 -n 480 --jinja -ctk q8_0 -ctv q8_0 -fa on -b 256 -ub 128 --no-warmup
```

Em outro terminal com o Python do Hermes ativo, execute o [script](../../mentoria.sh) a partir da raiz. Os caminhos da instalação local foram substituídos por caminhos relativos na versão publicada.

```bash
bash mentoria.sh 01-ubuntu
bash mentoria.sh 02-antes
bash mentoria.sh 03-depois
bash mentoria.sh 04-cenario
```

Nenhuma VM ou aplicação externa foi acessada nos cenários. O estado do login é demonstrado pelos [testes de regressão](../testes.txt). O texto gerado pelo modelo é uma interpretação sujeita a revisão.
