# Segurança para decisões de engenharia

Uma **vulnerabilidade** é uma fraqueza, como misturar dados de entrada com a estrutura de uma consulta. Uma **ameaça** é uma possível causa de dano, como alguém que tenta acessar dados de outra pessoa. **Risco** relaciona a chance de um evento com suas consequências para um ativo. Uma falha pode existir mesmo quando a exposição é pequena.

## Três perguntas sobre o impacto

- **Confidencialidade** — quem poderia ler informações que deveriam ser restritas?
- **Integridade** — que registro ou decisão poderia ser alterado indevidamente?
- **Disponibilidade** — quem ficaria sem o serviço e por quanto tempo?

Registre o efeito comprovado e separe consequências hipotéticas. Um erro em uma consulta isolada não prova indisponibilidade do servidor.

## Matriz qualitativa do projeto

Para o impacto, use a consequência plausível mais grave sustentada pelas evidências. Para a probabilidade, avalie o acesso necessário, a exposição e os controles que realmente funcionam.

| Nível | Impacto | Probabilidade |
|---|---|---|
| 1 | Efeito reversível em dados fictícios | Acesso restrito e ambiente isolado |
| 2 | Interrupção limitada ou acesso indevido de alcance restrito | Acesso condicionado a uma permissão ou a outra etapa |
| 3 | Dados sensíveis expostos em escala, alteração crítica ou parada prolongada | Caminho diretamente acessível e sem barreira eficaz comprovada |

| Impacto × probabilidade | 1 | 2 | 3 |
|---|---|---|---|
| 1 | Baixa | Baixa | Média |
| 2 | Baixa | Média | Alta |
| 3 | Média | Alta | Crítica |

A severidade contextual orienta a prioridade neste laboratório. Esta escala não é CVSS. Se faltar evidência, registre “indeterminada” e indique o dado necessário. Quando o caminho estiver mitigado, registre a evidência e os limites do reteste.

## Práticas para o laboratório

Separe SQL e valores usando parâmetros do driver. Para identificadores dinâmicos, selecione opções de uma lista permitida. Restrinja permissões da aplicação. Use bibliotecas de autenticação mantidas em produção, com hash de senha e salt individual. Evite segredos em logs. Mantenha dependências atualizadas, backups com restauração testada e um meio de recuperação antes de mudar acessos. Teste apenas recursos próprios e dados sintéticos.

CWE descreve classes de fraquezas. ATT&CK descreve comportamentos adversários. Uma associação exige contexto de exposição e objetivo. Consulte as fontes no README principal.
