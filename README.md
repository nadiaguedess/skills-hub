![skills-hub](assets/banner.png)

# skills-hub

![28 skills](https://img.shields.io/badge/skills-28-2ea44f) ![Claude Code & Cursor](https://img.shields.io/badge/Claude%20Code%20%26%20Cursor-compat%C3%ADvel-5b5bd6) ![PT-BR](https://img.shields.io/badge/idioma-PT--BR-0f766e) ![License: MIT](https://img.shields.io/badge/License-MIT-yellow)

Skills prontas para o **Claude Code** e o **Cursor**, em português, organizadas por categoria.

Uma skill é uma pasta com um arquivo `SKILL.md`: instruções que o agente carrega sozinho quando o assunto aparece (ou quando você chama pelo nome). Você copia a pasta, e o agente passa a saber fazer aquilo do seu jeito.

**Para quem é:** quem cria conteúdo em vídeo curto (Reels, TikTok, Shorts) e quer parar de travar no roteiro. Também serve para quem quer montar o próprio acervo de skills e precisa de um modelo organizado.

**No primeiro dia dá para:** instalar a pasta `skills/`, contar uma ideia bagunçada para a `fcc-roteirista-viral` e receber o vídeo planejado: formato, 3 ganchos, roteiro com tempos, como gravar, plano de edição, legenda e checklist.

---

## Como está organizado

```
skills/
  conteudo/        roteiro, gancho, estrutura, revisão, planejamento em lote
  formatos-video/  formatos de vídeo curto (tela dividida, narrado, cine...)
  edicao-video/    plano de edição a partir do roteiro
  automacao/       pronta para receber skills (vazia por enquanto)
  design/          pronta para receber skills (vazia por enquanto)
  dev/             pronta para receber skills (vazia por enquanto)
```

O repositório foi pensado para crescer: cada categoria é só uma pasta, e qualquer skill nova entra no mesmo padrão. Veja o mapa completo e a ordem sugerida de uso em [docs/visao-geral.md](docs/visao-geral.md).

O prefixo `fcc-` é apenas o identificador desta coleção de conteúdo.

---

## Catálogo

Nenhuma skill daqui exige programa extra: são só instruções em texto.

### Conteúdo

| Skill | O que faz | Quando usar |
|---|---|---|
| [`fcc-roteirista-viral`](skills/conteudo/fcc-roteirista-viral/SKILL.md) | a diretora: escolhe estrutura e formato e aplica as outras skills | sempre que tiver uma ideia de vídeo |
| [`fcc-tema-moral-intersecao`](skills/conteudo/fcc-tema-moral-intersecao/SKILL.md) | define começo, fim e a ponte entre eles | antes de qualquer roteiro |
| [`fcc-gancho`](skills/conteudo/fcc-gancho/SKILL.md) | 3 ganchos com mecanismos diferentes | para os primeiros segundos |
| [`fcc-estrutura-aida`](skills/conteudo/fcc-estrutura-aida/SKILL.md) | roteiro em Atenção, Interesse, Desejo, Ação | base de todo roteiro |
| [`fcc-estrutura-ihc`](skills/conteudo/fcc-estrutura-ihc/SKILL.md) | Identificação → História → Conteúdo | quando uma história real prova a ideia |
| [`fcc-estrutura-jeito-errado-certo`](skills/conteudo/fcc-estrutura-jeito-errado-certo/SKILL.md) | erro comum → descoberta → caminho certo | para corrigir um erro do público |
| [`fcc-estrutura-ele-eu-voce-futuro`](skills/conteudo/fcc-estrutura-ele-eu-voce-futuro/SKILL.md) | caso de outro → você → o público → o futuro | para ligar um caso conhecido à sua visão |
| [`fcc-estrutura-analise`](skills/conteudo/fcc-estrutura-analise/SKILL.md) | conflito → resultados → 3 motivos → moral | para analisar criador, marca ou caso |
| [`fcc-gatilhos-retencao`](skills/conteudo/fcc-gatilhos-retencao/SKILL.md) | lapida frase a frase para segurar até o fim | depois de estruturar |
| [`fcc-elementos-de-repeticao`](skills/conteudo/fcc-elementos-de-repeticao/SKILL.md) | frases, gestos e visuais fixos de uma série | ao criar formato ou série |
| [`fcc-sementes-e-cta`](skills/conteudo/fcc-sementes-e-cta/SKILL.md) | a ideia que o vídeo planta e o CTA certo | ao fechar o roteiro |
| [`fcc-revisao-tres-erros`](skills/conteudo/fcc-revisao-tres-erros/SKILL.md) | confere promessa, tom e descoberta | última revisão antes de gravar |
| [`fcc-esteira-sem-neura`](skills/conteudo/fcc-esteira-sem-neura/SKILL.md) | de um monte de ideias a 3 roteiros no mesmo formato | para produzir em lote |
| [`fcc-lapidacao-pos-post`](skills/conteudo/fcc-lapidacao-pos-post/SKILL.md) | lê os números e planeja a próxima leva | depois de postar |

### Formatos de vídeo

| Skill | O que faz | Quando usar |
|---|---|---|
| [`fcc-formato-tela-dividida`](skills/formatos-video/fcc-formato-tela-dividida/SKILL.md) | imagem forte numa metade, você na outra | caso de pessoa ou marca; na dúvida |
| [`fcc-formato-tela-verde`](skills/formatos-video/fcc-formato-tela-verde/SKILL.md) | você na frente, provas no fundo | história em tom de "deixa eu te contar" |
| [`fcc-formato-palestrinha`](skills/formatos-video/fcc-formato-palestrinha/SKILL.md) | explicar com slide, quadro ou TV | provar um ponto |
| [`fcc-formato-narrado`](skills/formatos-video/fcc-formato-narrado/SKILL.md) | cenas do processo com a sua voz por cima | quando não quer aparecer |
| [`fcc-formato-cine`](skills/formatos-video/fcc-formato-cine/SKILL.md) | quadro com bordas, fala de conselho | reflexão e opinião |
| [`fcc-formato-storytelling-visual`](skills/formatos-video/fcc-formato-storytelling-visual/SKILL.md) | cada frase vira objeto ou gesto | conceito abstrato |
| [`fcc-formato-experimento-social`](skills/formatos-video/fcc-formato-experimento-social/SKILL.md) | pergunta a pessoas reais | comparar reações |
| [`fcc-formato-conflito-situacional`](skills/formatos-video/fcc-formato-conflito-situacional/SKILL.md) | cena tensa e depois o conteúdo | mensagem urgente |
| [`fcc-formato-dinamismo`](skills/formatos-video/fcc-formato-dinamismo/SKILL.md) | câmera parada, você muda de posição | quem trava parado |
| [`fcc-formato-trivial`](skills/formatos-video/fcc-formato-trivial/SKILL.md) | fala enquanto faz algo do dia a dia | naturalidade |
| [`fcc-formato-dialogo`](skills/formatos-video/fcc-formato-dialogo/SKILL.md) | dois personagens, errado x certo | erro do público encenado |
| [`fcc-formato-caixinha-polemica`](skills/formatos-video/fcc-formato-caixinha-polemica/SKILL.md) | pergunta polêmica na tela + resposta | responder comentário |
| [`fcc-formatos-complementares`](skills/formatos-video/fcc-formatos-complementares/SKILL.md) | comparação, confessionário, lo-fi, bastidores | variar sem sair do padrão |

### Edição de vídeo

| Skill | O que faz | Quando usar |
|---|---|---|
| [`fcc-edicao-base`](skills/edicao-video/fcc-edicao-base/SKILL.md) | plano de edição trecho a trecho | com o roteiro final pronto |

---

## Pré-requisitos

- **Claude Code** ou **Cursor** (com suporte a Agent Skills).
- Só isso. As skills desta versão não usam scripts, Python nem ffmpeg.

---

## Instalar em 1 minuto

### Claude Code

1. Baixe este repositório (botão **Code → Download ZIP** ou `git clone`).
2. Copie as pastas de skill que quiser (ou todas) para:
   - **todas as suas pastas de projeto:** `~/.claude/skills/`
   - **só um projeto:** `.claude/skills/` dentro do projeto
3. Cada skill fica assim: `~/.claude/skills/fcc-gancho/SKILL.md`.
4. Abra o Claude Code e peça: *"Tenho uma ideia de vídeo sobre ___, planeja pra mim"*. Ou chame direto: `/fcc-roteirista-viral`.

Guia completo, com comandos para copiar tudo de uma vez: [docs/instalacao-claude-code.md](docs/instalacao-claude-code.md).

### Cursor

1. Baixe este repositório.
2. Copie as pastas de skill para:
   - **todas as suas pastas de projeto:** `~/.cursor/skills/`
   - **só um projeto:** `.cursor/skills/` dentro do projeto
3. No chat do agente, peça normalmente ou digite `/` e procure o nome da skill.

Detalhes: [docs/instalacao-cursor.md](docs/instalacao-cursor.md).

> **Importante:** copie as pastas de skill **sem** a pasta de categoria. O agente procura `skills/<nome-da-skill>/SKILL.md`, um nível só. As categorias existem para organizar o repositório.

### Outros agentes

O `SKILL.md` segue o padrão aberto [Agent Skills](https://agentskills.io). Agentes compatíveis costumam ler a mesma estrutura de pastas; confira a documentação do seu.

---

## Exemplo de uso

```
Quero gravar um vídeo contando que perdi um cliente grande porque demorei
pra responder no direct. Meu público é dono de pequeno negócio. Quero vender
minha consultoria de atendimento sem parecer propaganda.
```

A diretora devolve: estrutura (provavelmente I.H.C.), formato, 3 ganchos, roteiro com tempos, gravação, plano de edição, legenda e checklist. Fatos que você não informou aparecem como `[preencher: ...]`, nunca inventados.

---

## Exemplos reais feitos com estas skills

### 1. Entrevista com convidada (Filó Entrevista)

[Ver o Reel](https://www.instagram.com/reel/DgbC7kXMrAp/)

Conversa gravada num evento, com perguntas abertas para a convidada falar com as próprias palavras. Na edição, a entrevista é cortada nas respostas mais fortes e recebe legenda embutida. Todo episódio leva o mesmo selo, "Filó Entrevista", e fecha com uma pergunta para o público nos comentários.

Skills usadas nesse tipo de produção:
- [`fcc-roteirista-viral`](skills/conteudo/fcc-roteirista-viral/SKILL.md): monta o plano do vídeo de ponta a ponta.
- [`fcc-formato-experimento-social`](skills/formatos-video/fcc-formato-experimento-social/SKILL.md): prepara as perguntas, a abordagem e a autorização de imagem.
- [`fcc-elementos-de-repeticao`](skills/conteudo/fcc-elementos-de-repeticao/SKILL.md): define o selo fixo da série.
- [`fcc-gancho`](skills/conteudo/fcc-gancho/SKILL.md): escolhe a fala de abertura.
- [`fcc-gatilhos-retencao`](skills/conteudo/fcc-gatilhos-retencao/SKILL.md): decide a ordem das respostas.
- [`fcc-sementes-e-cta`](skills/conteudo/fcc-sementes-e-cta/SKILL.md): escreve a pergunta final da legenda.
- [`fcc-revisao-tres-erros`](skills/conteudo/fcc-revisao-tres-erros/SKILL.md): faz a conferência antes de postar.
- [`fcc-edicao-base`](skills/edicao-video/fcc-edicao-base/SKILL.md): define ritmo, cortes e legenda fora do rosto.

### 2. O perrengue do Monza

[Ver o Reel](https://www.instagram.com/reel/DfxQ4R4istQ/)

História pessoal contada para a câmera: o carro custou R$ 5.000 e, a cada conserto que aparece (radiador, carburador, bateria), entra na tela uma foto do gasto. Um contador no topo vai subindo até R$ 6.750. Cada novo gasto é uma virada da história, e o vídeo fecha perguntando qual foi o maior perrengue do público com carro.

Skills usadas nesse fluxo:
- [`fcc-roteirista-viral`](skills/conteudo/fcc-roteirista-viral/SKILL.md): monta o plano do vídeo.
- [`fcc-tema-moral-intersecao`](skills/conteudo/fcc-tema-moral-intersecao/SKILL.md): parte de um tema universal, o perrengue com carro.
- [`fcc-gancho`](skills/conteudo/fcc-gancho/SKILL.md): abre com o preço e a primeira imagem forte.
- [`fcc-estrutura-ihc`](skills/conteudo/fcc-estrutura-ihc/SKILL.md): organiza identificação, história e conteúdo.
- [`fcc-gatilhos-retencao`](skills/conteudo/fcc-gatilhos-retencao/SKILL.md): faz de cada gasto um "mas", com o contador segurando a curiosidade.
- [`fcc-sementes-e-cta`](skills/conteudo/fcc-sementes-e-cta/SKILL.md): fecha com uma pergunta que puxa comentário.
- [`fcc-edicao-base`](skills/edicao-video/fcc-edicao-base/SKILL.md): define as fotos entrando no tempo da fala e o contador na tela.

---

## Como contribuir / adicionar uma skill

1. Escolha a categoria (ou crie uma pasta nova em `skills/`).
2. Crie `skills/<categoria>/<nome-da-skill>/SKILL.md`. O nome da pasta é o nome da skill: minúsculas, números e hífen.
3. Comece o arquivo com o frontmatter:

   ```yaml
   ---
   name: nome-da-skill
   description: "O que faz e quando usar, numa ou duas frases. É isto que o agente lê para decidir se usa a skill."
   ---
   ```

4. No corpo, siga o padrão das outras: **Quando usar → Passo a passo → Formato da entrega → Checklist**.
5. Scripts ou arquivos de apoio vão em `scripts/` ou `references/` dentro da pasta da skill, sem caminhos da sua máquina.
6. Rode a conferência antes de abrir o pull request:

   ```
   python scripts/validar-sanitizacao.py
   ```

7. Acrescente a skill no catálogo deste README.

Regras da casa: texto autoral (nada copiado de curso pago, livro ou material fechado), nenhum dado pessoal, nenhuma chave ou token, nenhum caminho local.

---

## Testou? Conta pra gente

- ⭐ **Deixe uma Star** se as skills te ajudaram. Isso ajuda mais gente a achar o repositório.
- 💡 **Sugira uma skill nova** abrindo uma [Issue de sugestão](https://github.com/nadiaguedess/skills-hub/issues/new?template=sugerir-skill.md). Vale para qualquer categoria, inclusive as que ainda estão vazias: `automacao/`, `design/` e `dev/`.
- 🎬 **Mostre o que você fez** abrindo uma [Issue de exemplo](https://github.com/nadiaguedess/skills-hub/issues/new?template=compartilhar-exemplo.md) com o link do seu vídeo e as skills que usou. Os melhores entram na seção de exemplos.

---

## Licença e créditos

[MIT](LICENSE). Use, adapte e redistribua.

Inspiração: estudos sobre formatos virais de vídeo curto, entre eles o curso FCC de Hanah Franklin. Este repositório é independente, não é material oficial nem afiliado ao curso, e não reproduz conteúdo dele.

---

<sub>Feito por Nádia · [X](https://x.com/nadiagueds) · [Instagram](https://www.instagram.com/nadiaguedess/)</sub>
