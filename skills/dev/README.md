# dev

Skills de desenvolvimento: padrões de código, revisão, testes, deploy, documentação técnica.

Ainda não há skills aqui. A pasta existe para receber as próximas no mesmo padrão do restante do repositório.

## Como adicionar uma skill

1. Crie `skills/dev/<nome-da-skill>/SKILL.md` (nome em minúsculas, com hífen).
2. Comece com o frontmatter:

   ```yaml
   ---
   name: nome-da-skill
   description: "O que faz e quando usar."
   ---
   ```

3. Corpo: **Quando usar → Passo a passo → Formato da entrega → Checklist**.
4. Nada de URL interna, chave, token ou caminho da sua máquina nos exemplos; use valores fictícios óbvios.
5. Rode `python scripts/validar-sanitizacao.py` na raiz do repositório e acrescente a skill no catálogo do README.
