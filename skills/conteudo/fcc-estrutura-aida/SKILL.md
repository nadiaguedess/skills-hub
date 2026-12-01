---
name: fcc-estrutura-aida
description: "Escreve o roteiro na estrutura AIDA (Atenção, Interesse, Desejo, Ação), com a função e o tempo de cada bloco. É a base de todas as outras estruturas fcc-estrutura-* e a escolha padrão quando nenhuma outra encaixa."
---

# Estrutura AIDA

AIDA é a espinha de quase todo vídeo curto que funciona. As outras estruturas da coleção são variações dela.

## Quando usar

- Sempre que for escrever o texto corrido de um vídeo.
- Quando nenhuma estrutura específica (I.H.C., Jeito errado x certo, Ele → Eu → Você → Futuro, Análise) encaixa.
- Como base por baixo das estruturas específicas.

## Antes de começar

Rode `fcc-tema-moral-intersecao`. Você precisa do tema (começo), da moral (fim) e da interseção.

## Os 4 blocos

| Bloco | Função | Como fazer | Tempo em ~1 min |
|---|---|---|---|
| **A · Atenção** | fazer parar e escolher quem vai assistir | tema + curiosidade **ou** conflito | 0–5 s (1 a 2 frases) |
| **I · Interesse** | a maior parte; segura e prepara a prova | história, dado/estudo, passo a passo, exemplos (pode misturar) | 5–45 s |
| **D · Desejo** | a moral | fazer acreditar, sentir, querer | 45–55 s |
| **A · Ação** | o CTA | direto ou indireto; o mínimo é a ideia vendida | 55–60 s |

A duração acompanha a ideia; um minuto é referência.

## Passo a passo

1. **Atenção:** junte o tema com um gatilho (curiosidade ou conflito). Para opções, use `fcc-gancho`.
2. **Interesse:** escolha o caminho:
   - **história** real com conflito e mudança;
   - **argumento** com dado ou estudo (com fonte);
   - **conteúdo** mostrando como se faz;
   - **exemplos**.
   Passe pela interseção aqui.
3. **Desejo:** escreva a frase da moral. Ela tem que ser a conclusão natural do Interesse.
4. **Ação:** escolha o CTA com `fcc-sementes-e-cta`.
5. Lapide com `fcc-gatilhos-retencao` e confira com `fcc-revisao-tres-erros`.

## Formato da entrega

```
[A · 0–5 s]   fala: "..."
[I · 5–45 s]  fala: "..."  (interseção em ~XX s)
[D · 45–55 s] fala: "..."
[A · 55–60 s] fala: "..."
Duração estimada: XX s (~2,5 palavras por segundo)
```

## Edição (resumo)

- A Atenção é o gancho: a imagem ou cena mais forte vai no primeiro segundo.
- No Interesse, cada troca de assunto pede um corte ou uma imagem nova.
- Corte pausas, alterne o enquadramento a cada corte e use legenda curta fora do rosto. Detalhes em `fcc-edicao-base`.

## Checklist

- [ ] Atenção com tema + curiosidade ou conflito, em até 2 frases.
- [ ] O Interesse é a maior parte e prova a moral.
- [ ] O Desejo é uma frase clara.
- [ ] Há uma Ação (pelo menos a ideia vendida).
- [ ] Dados e histórias reais, com fonte.

## Exemplo ilustrativo

Nutricionista falando de lancheira infantil:
- **A:** "O lanche 'saudável' que mais aparece na lancheira tem mais açúcar que um refrigerante." (filhos + curiosidade)
- **I:** a comparação de rótulos, com a fonte dos números.
- **D:** "Não é proibir, é saber ler o rótulo."
- **A:** "Comenta LANCHEIRA que eu te mando a lista de trocas."
