# Revisão defensiva do login

Análise do código local acompanhada por testes em SQLite. Este relatório foi elaborado durante o desenvolvimento e não é uma transcrição do Hermes.

| Campo | Diagnóstico |
|---|---|
| Escopo | Função login em duas versões, banco em memória e contas fictícias. Nenhuma conexão de rede. |
| Evidência e causa | Em laboratorio/antes.py o nome é concatenado à consulta. O apóstrofo de D'Ávila encerra o literal cedo e o SQLite sinaliza erro de sintaxe. A construção permite que dados interfiram na gramática da consulta, característica de CWE-89. |
| Impacto | 1. A tentativa legítima falha. A disponibilidade daquela operação é afetada. Não se demonstrou leitura indevida, mudança de dados ou acesso sem senha. |
| Probabilidade | 1 para abuso por terceiros no laboratório isolado. O erro funcional é reproduzível sempre que se usa o nome de teste. |
| Severidade | Baixa no laboratório (1 × 1). Corrigir antes de reutilizar o código. |
| Correção e reversão | app.py mantém o texto SQL fixo e envia o nome em uma tupla. A verificação da senha permanece separada. Se houver regressão, interromper a entrega e restaurar uma versão parametrizada conhecida. Manter a versão anterior restrita ao teste. |
| Validação | O mesmo nome agora funciona. Uma senha incorreta e uma conta inexistente são rejeitadas. O teste com Mock confere os dois argumentos recebidos pelo driver. A concatenação foi eliminada nesse ponto. |

## Leitura da evidência

O teste da versão anterior passa quando detecta a exceção esperada. O segundo confirma o comportamento corrigido. O teste do driver complementa a observação funcional, pois aceitar um apóstrofo, por si só, não comprova parametrização.

A classe da fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html). [T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) seria pertinente se alguém explorasse uma aplicação exposta à internet para obter acesso inicial. Esse comportamento não foi observado neste exercício. A comparação com um cenário público é hipotética.

## Limites

A revisão não cobre sessões, transporte, limitação de tentativas ou diferenças de tempo de resposta para contas inexistentes. O exemplo é didático. Para produção, use o sistema de autenticação mantido pelo framework e revise suas configurações.
