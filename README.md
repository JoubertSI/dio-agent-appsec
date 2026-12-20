# DIO Agent · Mentor de AppSec

**Desafio DIO | Joubert Felipe Pinheiro | Python e SQLite**

O que muda quando um login sai de um laboratório isolado e passa a receber dados da internet? Este projeto ensina o agente a investigar essa pergunta antes de propor uma correção. A mesma fraqueza pode exigir prioridades diferentes conforme os dados, o acesso e os controles.

A especialização usa instruções em Markdown, sem treinamento de modelo. Parti do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c) e preservei o [guia da DIO](DIO-original.md) e as skills originais.

## Resultado do laboratório

O sobrenome fictício D'Ávila provocava um erro na consulta concatenada. Com parâmetros, o SQLite recebe o nome como um único valor. A senha continua sendo verificada separadamente.

[Antes](laboratorio/antes.py) · [Depois](app.py) · [Análise de risco](evidencias/analise.md) · [Testes](tests/test_projeto.py) · [Saída integral](evidencias/testes.txt)

![Resultado da execução local dos testes](evidencias/testes.svg)

## Evidências do Hermes

Executei quatro sessões guiadas com o Hermes 1.0.8 e o modelo local Qwen2.5-3B-Instruct. Carreguei a skill explicitamente e separei as etapas para avaliar uma decisão por vez. As capturas mostram a pergunta final e a resposta do terminal. O [registro do experimento](evidencias/hermes/README.md) inclui as entradas completas, os limites observados e as instruções de reprodução.

| Etapa | Evidência |
|---|---|
| Contexto | [Pergunta sobre o servidor Ubuntu antes de qualquer comando](evidencias/hermes/01-ubuntu.png) |
| Diagnóstico | [Comparação do SQL anterior com o corrigido](evidencias/hermes/02-antes.png) |
| Reteste | [Revisão da função login em app.py](evidencias/hermes/03-depois.png) |
| Risco | [Mudança de prioridade em um cenário hipotético](evidencias/hermes/04-cenario.png) |

![Triagem guiada no Hermes](evidencias/hermes/01-ubuntu.png)

**O que aprendi com a revisão** — em uma tentativa inicial, o modelo sugeriu colocar parênteses na concatenação. Isso manteria a falha. Acrescentei uma verificação à skill e usei o teste do driver para exigir evidência de que o SQL fica fixo e o valor chega em outro argumento. No cenário público, o modelo mencionou também alterações e interrupções. A hipótese fornecida sustentava apenas o risco de leitura em massa. A classificação revista consta no registro do experimento.

## O que foi acrescentado

| Arquivo | Função |
|---|---|
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Conduz a triagem, a revisão defensiva e o reteste. |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Explica como avaliar o comportamento do mentor. |
| [security-basics.md](agent/knowledge/security-basics.md) | Define ameaça, vulnerabilidade, risco, a tríade de segurança e a matriz. |
| [persona.md](agent/persona.md) | Orienta o mentor a perguntar uma coisa por vez e aguardar. |
| [AGENTS.md](AGENTS.md) | Registra a nova skill e aponta para o conhecimento de segurança. |

**Melhoria escolhida** — relatório padronizado com uma matriz 3 × 3. Impacto e probabilidade recebem justificativas independentes. Um problema limitado ao laboratório pode ter severidade baixa. Um cenário público com impacto amplo e acesso direto pode chegar a crítica. Quando faltam dados, a classificação fica pendente.

## Executar no VS Code

1. Extraia o ZIP e abra a pasta dio-agent-appsec que contém AGENTS.md. Abra o terminal integrado nessa pasta.
2. Com Python 3.11 ou superior e suporte a scrypt, execute no PowerShell os comandos abaixo. O laboratório usa apenas a biblioteca padrão. No Linux ou WSL, substitua py por python3.

```powershell
py app.py
py -m unittest discover -s tests -v
```

3. Siga a [instalação oficial do Hermes](https://hermesagent.com/docs/getting-started/installation) para seu sistema e configure um provedor de modelo pelo assistente. Abra novamente o terminal na raiz do projeto.

```powershell
Get-Location
Test-Path .\AGENTS.md
hermes
```

Se Test-Path retornar False, abra a pasta correta antes de iniciar o Hermes. Se o harness pedir confiança no projeto, revise os arquivos antes de concedê-la.

4. Em uma conversa nova, diga “Meu servidor Ubuntu de laboratório está exposto à internet. O que faço primeiro?”. Verifique se o agente aguarda uma resposta antes de sugerir comandos. Use o [roteiro de validação](docs/validacao.md) para comparar os três cenários e registrar as capturas reais.

Os testes automatizados cobrem o login, os metadados e os links locais. O [teste de contexto do Hermes](evidencias/hermes.txt) confirmou as referências do AGENTS.md na raiz.

## Referências técnicas

- [OWASP · Prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [Python · Parâmetros do SQLite](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
- [MITRE · CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK · T1190](https://attack.mitre.org/techniques/T1190/)
