# design

Skills de design: identidade visual, carrosséis, thumbnails, paletas, tipografia, ilustrações e animações.

Ainda não há skills aqui. A pasta existe para receber as próximas no mesmo padrão do restante do repositório.

## Como adicionar uma skill

1. Crie `skills/design/<nome-da-skill>/SKILL.md` (nome em minúsculas, com hífen).
2. Comece com o frontmatter:

   ```yaml
   ---
   name: nome-da-skill
   description: "O que faz e quando usar."
   ---
   ```

3. Corpo: **Quando usar → Passo a passo → Formato da entrega → Checklist**.
4. Imagens de exemplo só se forem suas ou livres para redistribuir; nada de logo ou marca de terceiros.
5. Rode `python scripts/validar-sanitizacao.py` na raiz do repositório e acrescente a skill no catálogo do README.
