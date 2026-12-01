# Instalar no Claude Code

O Claude Code lê skills de duas pastas:

| Onde | Caminho | Vale para |
|---|---|---|
| Pessoal | `~/.claude/skills/<nome-da-skill>/SKILL.md` | todos os seus projetos neste computador |
| Projeto | `.claude/skills/<nome-da-skill>/SKILL.md` | só aquele projeto (dá para versionar e dividir com o time) |

No Windows, `~` é a sua pasta de usuário (`%USERPROFILE%`).

## Passo a passo

1. Baixe o repositório: **Code → Download ZIP** no GitHub e descompacte, ou `git clone`.
2. Crie a pasta de destino, se não existir.
3. Copie as pastas de skill **sem** a pasta de categoria. Exemplo:

   ```
   skills/conteudo/fcc-gancho/   →   ~/.claude/skills/fcc-gancho/
   ```

### Copiar todas de uma vez

macOS / Linux:

```bash
mkdir -p ~/.claude/skills
for d in skills/*/*/; do cp -R "${d%/}" ~/.claude/skills/; done
```

Windows (PowerShell), dentro da pasta do repositório:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Get-ChildItem skills -Directory | Get-ChildItem -Directory | Copy-Item -Destination "$HOME\.claude\skills" -Recurse -Force
```

As pastas `automacao`, `design` e `dev` não têm skills ainda, então nada delas é copiado.

## Usar

- **Automático:** fale normalmente. Quando o assunto combina com a descrição de uma skill, o Claude carrega a skill sozinho.
- **Pelo nome:** digite `/` e o nome, por exemplo `/fcc-roteirista-viral`.
- Skill nova ou alterada costuma aparecer na mesma sessão. Se não aparecer, rode `/reload-skills` ou reinicie o Claude Code.

### Prompt de exemplo

```
/fcc-roteirista-viral
Quero um vídeo sobre a vez que um cliente me pediu desconto na frente de outros
clientes. Público: dono de salão de beleza. Objetivo: autoridade.
```

## Problemas comuns

- **A skill não aparece:** confira se o caminho é `skills/<nome>/SKILL.md` (um nível só) e se o arquivo começa com `---` na primeira linha.
- **Carrega a skill errada:** chame pelo nome com `/`.

Documentação oficial: https://code.claude.com/docs/en/skills
