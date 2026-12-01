# automacao

Skills que automatizam tarefas repetitivas: organizar arquivos, montar relatórios, rotinas com planilhas, integrações entre ferramentas.

Ainda não há skills aqui. A pasta existe para receber as próximas no mesmo padrão do restante do repositório.

## Como adicionar uma skill

1. Crie `skills/automacao/<nome-da-skill>/SKILL.md` (nome em minúsculas, com hífen).
2. Comece com o frontmatter:

   ```yaml
   ---
   name: nome-da-skill
   description: "O que faz e quando usar."
   ---
   ```

3. Corpo: **Quando usar → Passo a passo → Formato da entrega → Checklist**.
4. Scripts vão em `scripts/` dentro da pasta da skill, sem caminho da sua máquina, sem chave nem token (use variável de ambiente e documente o nome dela).
5. Rode `python scripts/validar-sanitizacao.py` na raiz do repositório e acrescente a skill no catálogo do README.
