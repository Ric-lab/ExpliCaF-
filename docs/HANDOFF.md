# Ponto de retomada

A [identidade editorial](editorial/README.md) está documentada. O
[mapa inicial](editorial/episodios-iniciais.md) é provisório. O
[TODO](todo.json) registra as prioridades.

**Próximo passo** · EF-008. Voz oficial, formato 35mm e roteiro editorial em 3 fases definidos pelo
responsável ([voz e mascote](handoffs/2026-12-18-voz-fenrir-e-peregrino.md),
[guia da Missa](handoffs/2026-12-18-missa-linha-do-tempo.md)):
- **Voz oficial:** **`Fenrir`** no **Gemini 3.8 Flash TTS** (Vertex AI, projeto
  `explicafe`, atuação cena a cena via `speech_metadata.style` + `<short pause>`,
  orçamento mensal de R$ 30 configurado).
- **Formato audiovisual oficial:** **fotorrealismo cinematográfico 35mm puro** +
  voz **Fenrir**, com **O Peregrino** (`preview/sala/peregrino.jpg`) como ícone e
  marca oficial do canal (sem avatar falante renderizado em CPU).
- **Escada editorial em 3 fases:**
  1. **Fase 1 · Guia em Linha do Tempo da Santa Missa (concluído e em validação):**
     [docs/editorial/missa-linha-do-tempo.md](editorial/missa-linha-do-tempo.md) e
     `preview/sala/missa-linha-do-tempo-fenrir.mp4` (18 marcos cronológicos com base
     na 3ª Edição do Missal Romano da CNBB e na IGMR).
  2. **Fase 2 · Domingos Litúrgicos ("o café antes da Missa"):** episódios semanais
     preparando a compreensão das leituras dominicais (destacando a lente de cada
     Evangelista nos paralelos ou a ponte com a 1ª Leitura) e convidando sempre à
     participação presencial na paróquia e à escuta da homilia do pároco (`IGMR n. 66`).
     **Formato oficial aprovado em 30/12/2026** (modelo da v8 do Muse,
     `videos/primeiro-domingo-do-advento/roteiro-v8-papiro.md`):
     - **vertical 9:16** (não 16:9);
     - Anos **A, B e C no mesmo vídeo**, leitura por leitura;
     - trecho bíblico na tela em **cartão de papiro** quando a narração cita a leitura;
     - **b-roll próprio por leitura**, narração contínua sem cortes;
     - texto na tela **do Lecionário/Bíblia da CNBB**, numeração católica dos salmos
       (ex.: Sl 121(122)) e acentuação completa;
     - fechamento **sempre** com o convite para ir à Missa e ouvir a homilia do padre.
     - Ano litúrgico de referência: [mapa 2027](../videos/primeiro-domingo-do-advento/mapa-ano-liturgico-2027.md).
  3. **Fase 3 · Livros da Bíblia toda:** sequência cronológica do cânon católico.
- **Sala de Exibição atualizada** (`https://ric-lab.github.io/ExpliCaF-/sala/`):
  apresenta `missa-linha-do-tempo-fenrir.mp4` (Guia completo da Missa),
  `pedro-gemini-fenrir.mp4` (Pedro 35mm oficial), **O Peregrino** e `arca.mp4`.
- **Edição conjunta**: [composicoes/pedro](../composicoes/pedro/index.html)
  ([skill HyperFrames](skills/hyperframes.md),
  [decisão 005](decisions/005-hyperframes-e-player.md)). Consultar também a
  [validação offline](handoffs/2026-12-17-antigravity-validacao.md), o
  [piloto privado](handoffs/2026-12-17-piloto.md) e o
  [guia de produção](skills/piloto-curto.md).

**Pesquisa paralela** · EF-004 e EF-005. Obter a ficha de créditos da edição
CNBB e os termos oficiais indicados na [biblioteca](editorial/referencias.md).
Conferir as [seis fichas](editorial/fichas.md) com a edição e as notas,
começando por Gn 2,4 e 4,8. Revisar a proposta de dividir EP-02 em
Gn 3,24 com o responsável antes de mudar o catálogo ou escrever roteiros.

[Registro das fichas](handoffs/2026-12-16-fichas.md)

EF-007 autorizou o teste privado. A [arquitetura definitiva](decisions/003-producao-audiovisual.md)
e a publicação continuam em aberto.

A [central de produção](producao/central.md) está pronta para conferência.
EF-002 concluída: a prévia está em https://ric-lab.github.io/ExpliCaF-/ e a sala
de exibição em https://ric-lab.github.io/ExpliCaF-/sala/. Vídeos novos entram
em `preview/sala` e chegam ao site por PR para `preview`.

[Registro da entrega editorial](handoffs/2026-11-24-identidade-editorial.md)

[Registro da pesquisa audiovisual](handoffs/2026-11-24-pesquisa-audiovisual.md)

[Registro da central de produção](handoffs/2026-11-24-central-producao.md)
