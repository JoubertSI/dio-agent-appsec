# Entrega na DIO

Depois de validar os cenários, salve as capturas sem dados pessoais na pasta evidencias e adicione links no README. Atualize o estado da validação de acordo com o resultado.

Para publicar uma cópia nova com Git e GitHub CLI instalados, abra o terminal na pasta extraída e execute um comando de cada vez. Se já estiver autenticado na conta certa, pule o login.

```powershell
gh auth login
gh auth status
git init -b main
git add .
git status --short
```

Confira a lista. Se houver chaves, configurações pessoais ou credenciais, remova esses itens da seleção antes de continuar.

```powershell
git commit -m "Adiciona mentoria AppSec e testes de parametrização no DIO Agent"
gh repo create dio-agent-appsec --public --source=. --remote=origin --push
gh repo view --json url,visibility
```

Confirme que o resultado contém PUBLIC. Abra a URL retornada em uma janela anônima e envie essa URL à DIO.

## Sugestão de postagem para depois da publicação

Um sobrenome com apóstrofo foi suficiente para quebrar o login do meu laboratório em Python. Foi assim que comecei a explorar SQL Injection no desafio da DIO.

Especializei o DIO Agent com uma skill de AppSec em Markdown. O roteiro orienta o mentor a entender o contexto, avaliar o risco e pedir evidências da correção. No laboratório, separei os valores da consulta SQL e validei a mudança com testes automatizados.

Qual cenário você usaria para testar esse mentor?

#DIO #Python #AppSec #DevSecOps
