# Instalar no Cursor

O agente do Cursor lê skills no formato `SKILL.md` (padrão Agent Skills). Pastas que ele procura:

| Onde | Caminho | Vale para |
|---|---|---|
| Projeto | `.cursor/skills/<nome-da-skill>/SKILL.md` | só aquele projeto |
| Projeto (padrão aberto) | `.agents/skills/<nome-da-skill>/SKILL.md` | só aquele projeto |
| Usuário | `~/.cursor/skills/<nome-da-skill>/SKILL.md` | todos os seus projetos |
| Compatibilidade | `.claude/skills/` e `~/.claude/skills/` | também são lidas |

Ou seja: se você já instalou para o Claude Code em `~/.claude/skills/`, o Cursor também enxerga.

## Passo a passo

1. Baixe o repositório (**Code → Download ZIP** ou `git clone`).
2. Copie as pastas de skill **sem** a pasta de categoria:

   ```
   skills/conteudo/fcc-gancho/   →   ~/.cursor/skills/fcc-gancho/
   ```

### Copiar todas de uma vez

macOS / Linux:

```bash
mkdir -p ~/.cursor/skills
for d in skills/*/*/; do cp -R "${d%/}" ~/.cursor/skills/; done
```

Windows (PowerShell), dentro da pasta do repositório:

```powershell
New-Item -ItemType Directory -Force "$HOME\.cursor\skills" | Out-Null
Get-ChildItem skills -Directory | Get-ChildItem -Directory | Copy-Item -Destination "$HOME\.cursor\skills" -Recurse -Force
```

## Usar

- **Automático:** o agente aplica a skill quando acha que ela é relevante para o pedido.
- **Pelo nome:** no chat do agente, digite `/` e procure o nome da skill (ex.: `fcc-roteirista-viral`).
- Não precisa ligar nenhuma opção para skills locais. Há uma opção separada nas configurações de agentes para sincronizar skills com agentes na nuvem, se você usar.

### Prompt de exemplo

```
Usa a fcc-esteira-sem-neura com estas ideias e me devolve 3 roteiros:
- cliente que pediu orçamento às 23h
- por que parei de dar desconto
- o erro que quase me fez fechar a loja
```

## Problemas comuns

- **A skill não aparece:** o `name` do frontmatter precisa ser igual ao nome da pasta, e o caminho precisa ter um nível só (`skills/<nome>/SKILL.md`).
- **Versão antiga do Cursor:** atualize; o suporte a skills é recente.

Os caminhos acima foram conferidos na documentação oficial em dezembro de 2026. Se algo mudar, confira a página de skills na documentação do Cursor.
