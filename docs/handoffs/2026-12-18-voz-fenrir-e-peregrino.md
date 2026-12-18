# 18/12/2026 · Voz oficial (Fenrir) e personagem principal (O Peregrino)

## Decisões aprovadas pelo responsável

1. **Voz oficial do canal:** **`Fenrir`** no **Gemini 3.8 Flash TTS** (via Vertex AI, projeto `explicafe`, com orçamento mensal configurado em R$ 30/mês).
   - Todos os motores offline em CPU testados anteriormente (Qwen3-TTS, F5-TTS pt-BR, OmniVoice pt-BR, Chatterbox V3 pt-BR e Kokoro ONNX) e o Edge Neural foram descartados por falta de interpretação dramática para storytelling religioso.
   - O **Gemini 3.8 Flash TTS** permite direção de atuação cena a cena (`speech_metadata.style` por trecho + `<short pause>`), entregando pausas dramáticas, tensão na tempestade, alívio no resgate e solenidade no fecho.
   - O alinhamento de cortes, legendas e trilha usa **Whisper (`faster_whisper`) local offline** com timestamps palavra a palavra.
2. **Personagem principal / ícone do canal:** **O Peregrino** (`preview/sala/peregrino.jpg`).
   - Contador de histórias jovem em estética tátil stop-motion/35mm (túnica de linho creme, manto terracota, bolsa de couro, caneca de café fumegante e pergaminho), interpretado pela voz **Fenrir**.
   - Aprovado entre três opções testadas (Xícara, Ovelhinha e Peregrino).
3. **Presença do criador em vídeo (próxima etapa):**
   - O formato visual varia conforme o episódio (tela cheia no gancho/fecho, tela dividida ou bolha PiP), combinando **O Peregrino**, as cenas bíblicas fotorrealistas 35mm e futuras inserções com lip-sync na voz **Fenrir**.

## Privacidade preservada

- Nenhuma gravação pessoal, chave de API ou identificador de voz privada foi commitado no repositório público.
- A voz oficial **Fenrir** é uma voz pré-construída de estúdio do Google, dispensando o envio de áudio pessoal para produção cotidiana.

## Estado da Sala de Exibição

- Publicado em `https://ric-lab.github.io/ExpliCaF-/sala/`:
  - `pedro-gemini-fenrir.mp4` — Pedro (Mt 14,22–33), 1:38, 16 cenas fotorrealistas 35mm sem rosto divino, novo fecho impessoal sem primeira pessoa e narração atuada em **Fenrir**.
  - `peregrino.jpg` — Ficha visual oficial do personagem principal (**O Peregrino**).
  - `arca.mp4` — Referência visual de arte (Noé).
- Arquivos intermediários de audição/testes anteriores foram removidos de `preview/sala/` para manter o repositório enxuto.

## Próximos passos para o próximo parceiro

1. Definir a primeira cena animada/lip-sync com **O Peregrino** (gancho/fecho ou tela dividida) falando com a voz **Fenrir** e validar com o responsável.
2. Produzir **Noé v2** (`docs/editorial/noe-leitura.md`) no mesmo padrão: **Fenrir** (Gemini 3.8 Flash TTS) + fotorrealismo 35mm + regra sem primeira pessoa + **O Peregrino**.
3. Manter a pesquisa paralela de EF-004 e EF-005.
