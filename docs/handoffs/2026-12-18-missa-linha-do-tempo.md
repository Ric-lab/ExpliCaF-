# 18/12/2026 · Guia em Linha do Tempo da Santa Missa e roteiro editorial em 3 fases

## Decisões aprovadas pelo responsável

1. **Formato audiovisual oficial consolidado:**
   - **Fotorrealismo cinematográfico 35mm em tela cheia** (sem rosto divino) + narração atuada na voz oficial **`Fenrir`** (**Gemini 3.8 Flash TTS** via Vertex AI, projeto `explicafe`), mantendo **O Peregrino** como ícone/marca oficial do canal (evitando boneco falante renderizado em CPU).
2. **Estratégia editorial em 3 fases:**
   - **Fase 1 · Guia da Santa Missa (entregue):** [Guia Mestre & Linha do Tempo da Santa Missa](../editorial/missa-linha-do-tempo.md) e vídeo completo `missa-linha-do-tempo-fenrir.mp4` publicado na Sala de Exibição, percorrendo o mapa do presbitério, vestes/cores litúrgicas, posturas do corpo e todos os **18 marcos cronológicos** (`00` a `18`), fundamentado na **3ª Edição Típica do Missal Romano da CNBB (2023)**, na **IGMR** e nos estudos litúrgicos da CNBB.
   - **Fase 2 · Domingos Litúrgicos ("o café antes da Missa"):** Vídeos semanais explicando a história e o contexto das leituras de cada domingo (comparando a lente dos Evangelistas quando houver paralelos nos Anos A, B e C, ou a conexão com a 1ª Leitura), sempre concluindo com o convite explícito para participar **presencialmente da Missa na própria paróquia e ouvir a homilia do padre** (`IGMR n. 66`), posicionando o canal como aliado pastoral dos párocos.
   - **Fase 3 · Cânon Bíblico Completo:** Sequência cronológica cobrindo todos os livros da Bíblia católica.

## Entrega técnica e audiovisual

- **Documento de referência e roteiro base:** [docs/editorial/missa-linha-do-tempo.md](../editorial/missa-linha-do-tempo.md).
- **Vídeo completo na Sala de Exibição:** `preview/sala/missa-linha-do-tempo-fenrir.mp4` (capa `preview/sala/missa-capa.jpg`), com:
  - 42 planos fotorrealistas 35mm (29 fotografias originais verificadas quadro a quadro: sem rosto divino, hóstia ázima branca, água benta, luz vermelha do sacrário, gota d'água no cálice, lavabo, epiclese, fração do pão, fila da comunhão, silêncio pós-comunhão e portas abertas no envio);
  - HUD superior animado com **barra dourada de progresso dos 19 nós (`00` a `18`)**, bloco litúrgico ativo, pílula de postura (`DE PÉ`, `SENTADO`, `DE JOELHOS`, `EM PROCISSÃO`) e destaque dourado nos momentos-chave de oração (perdão, pedidos e ação de graças);
  - Legendas sincronizadas palavra a palavra (alinhamento forçado do texto original sobre timestamps do `faster_whisper`, zero erros ortográficos de ASR) e paisagem sonora sacra com toque de sineta, gotas d'água e redução dramática nos três silêncios sagrados (`IGMR nn. 45, 51, 54 e 88`).

## Próximos passos

1. Validar com o responsável o vídeo completo da **Linha do Tempo da Santa Missa** na Sala de Exibição (`https://ric-lab.github.io/ExpliCaF-/sala/`).
2. Iniciar o primeiro roteiro da **Fase 2 (Domingos Litúrgicos)** seguindo o calendário litúrgico vigente ou festa escolhida pelo responsável.
