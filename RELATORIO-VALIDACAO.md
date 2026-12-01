# Relatório de validação

Gerado em: 2026-12-01 22:50 (America/Sao_Paulo)

## Pastas lidas (somente leitura)

1. Pasta de skills de conteúdo em vídeo do acervo pessoal (Dropbox, subpasta `skills-edicao`): 28 pastas de skill + 1 índice (`MAPA.md`, não aberto; não é skill).
2. Pasta de skills sincronizadas do Claude: 23 skills `fcc-*` (mesmo tamanho em bytes das que estão na pasta 1; a pasta 1 foi usada como fonte) + 34 outras skills. O arquivo de controle da sincronização e a pasta temporária de staging não foram abertos.

Nenhum arquivo de origem foi alterado, movido ou copiado. Os `SKILL.md` deste repositório foram **reescritos do zero**, em texto autoral, a partir do fluxo prático de cada skill.

## Skills encontradas x lista de partida (28)

| Slug | Pasta 1 | Pasta 2 | Situação | Categoria no hub |
|---|---|---|---|---|
| fcc-roteirista-viral | sim | sim | incluída | conteudo |
| fcc-tema-moral-intersecao | sim | sim | incluída | conteudo |
| fcc-elementos-de-repeticao | sim | sim | incluída | conteudo |
| fcc-gancho | sim | sim | incluída | conteudo |
| fcc-gatilhos-retencao | sim | sim | incluída | conteudo |
| fcc-sementes-e-cta | sim | sim | incluída | conteudo |
| fcc-revisao-tres-erros | sim | sim | incluída | conteudo |
| fcc-estrutura-aida | sim | sim | incluída | conteudo |
| fcc-estrutura-analise | sim | sim | incluída | conteudo |
| fcc-estrutura-ele-eu-voce-futuro | sim | sim | incluída | conteudo |
| fcc-estrutura-ihc | sim | sim | incluída | conteudo |
| fcc-estrutura-jeito-errado-certo | sim | sim | incluída | conteudo |
| fcc-esteira-sem-neura | sim | não | incluída | conteudo |
| fcc-lapidacao-pos-post | sim | não | incluída | conteudo |
| fcc-formato-tela-dividida | sim | sim | incluída | formatos-video |
| fcc-formato-tela-verde | sim | sim | incluída | formatos-video |
| fcc-formato-palestrinha | sim | sim | incluída | formatos-video |
| fcc-formato-narrado | sim | sim | incluída | formatos-video |
| fcc-formato-cine | sim | sim | incluída | formatos-video |
| fcc-formato-storytelling-visual | sim | sim | incluída | formatos-video |
| fcc-formato-experimento-social | sim | sim | incluída | formatos-video |
| fcc-formato-conflito-situacional | sim | sim | incluída | formatos-video |
| fcc-formato-dinamismo | sim | sim | incluída | formatos-video |
| fcc-formato-trivial | sim | sim | incluída | formatos-video |
| fcc-formato-dialogo | sim | sim | incluída | formatos-video |
| fcc-formato-caixinha-polemica | sim | não | incluída | formatos-video |
| fcc-formatos-complementares | sim | não | incluída | formatos-video |
| fcc-edicao-base | sim | não | incluída | edicao-video |

Presentes: 28 de 28. Ausentes: nenhuma. Caminho novo de cada uma: `skills/<categoria>/<slug>/SKILL.md`.

## O que foi removido na reescrita

- Citações de módulo, aula e quadro de tarefas do curso, tabelas copiadas e todos os "exemplos aplicados do curso" (trocados por exemplos ilustrativos próprios, marcados como tal).
- Nomes de pessoas reais citadas como exemplo no material.
- Caminhos locais e referências a arquivos da máquina (o `formato-ativo.md` virou arquivo opcional na pasta do projeto de quem usa).
- Referências a skills de edição que não fazem parte deste repositório; no lugar, passos genéricos (cortar pausas, alternar enquadramento, legenda fora do rosto).
- Parâmetros numéricos de edição que vinham de skill interna (não do roteiro).
- Marcas "[sugestão do Claude]" e nomes de pessoas como destinatárias.

## Extras avaliadas e não incluídas nesta leva

| Grupo | Qtd. | Motivo |
|---|---|---|
| Skills oficiais de terceiros (documentos, planilhas, apresentações, PDF, navegador, pesquisa, criador de skills, memória, etc.) | 13 | não são autorais; licença própria do fornecedor |
| Skills que envolvem ferramentas ou motores de terceiros (animação web, motion design, vídeo em React, figuras isométricas) | 7 | conteúdo baseado em projetos de terceiros, com licença e sub-skills externas que não estão nas pastas autorizadas |
| Skills de edição técnica `video-editar-*` | 8 | construídas sobre análises de vídeos de criadores reais (com @), apontam para pasta de referências fora das autorizadas e trazem CTAs internos; reescrever sem isso exige decisão da dona do acervo |
| Esteira interna de vídeos da empresa e projetos pessoais | 6 | regra do pedido: skills internas não entram |

Total de extras: 34. Nenhuma entrou. Decisão sobre as `video-editar-*` fica para a dona do acervo.

## Citadas e fora das pastas autorizadas

- `editar-reel-falado`: citada pelas skills originais; não está em nenhuma das duas pastas.
- `video-editar-falado-texto-gigante`: citada; não está em nenhuma das duas pastas.
- As demais `video-editar-*` citadas no pedido estão na pasta 2 (ver tabela de extras).

## Resultado do script

```
$ python scripts/validar-sanitizacao.py
Arquivos de texto varridos: 38
SKILL.md conferidos: 28
Links relativos do README conferidos: 47

PASSOU: nenhuma ocorrência encontrada.
```

Teste negativo: uma cópia do script rodada numa pasta temporária com ocorrências plantadas (caminho local nos 3 formatos, nome da empresa, projeto interno, id de voz, id de prompt, chave no estilo "sk-", nome de variável de chave, e-mail, telefone, UUID, citação de módulo/aula, quadro de tarefas, `.env.local`, SKILL.md sem `description`, `name` diferente da pasta, link quebrado) **falhou em todas**, como esperado.

Revisão manual extra (o que o script não pega): busca por nomes de pessoas do material, siglas internas de fonte, "sugestão do Claude" e nomes de skills de edição internas. Nada encontrado nas skills. Única menção ao curso: uma linha de inspiração no README, com aviso de que não há afiliação nem reprodução de conteúdo.

## Checklist

- [x] Nenhuma skill original foi alterada
- [x] Projeto criado só na pasta de destino, que não existia e foi criada agora
- [x] README com catálogo, instalação Claude Code e Cursor, licença MIT
- [x] Placeholders `automacao`, `design`, `dev` no lugar
- [x] Script de sanitização passou
- [x] Sem `git init` / `git remote` / `git push` / repositório no GitHub
- [x] Sem publicação e sem mensagem enviada
