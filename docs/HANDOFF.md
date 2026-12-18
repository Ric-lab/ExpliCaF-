# Ponto de retomada

A [identidade editorial](editorial/README.md) está documentada. O
[mapa inicial](editorial/episodios-iniciais.md) é provisório. O
[TODO](todo.json) registra as prioridades.

**Próximo passo** · EF-008. Voz oficial e personagem principal definidos pelo
responsável ([registro](handoffs/2026-12-18-voz-fenrir-e-peregrino.md)):
- **Voz oficial:** **`Fenrir`** no **Gemini 3.8 Flash TTS** (Vertex AI, projeto
  `explicafe`, atuação cena a cena via `speech_metadata.style` + `<short pause>`,
  orçamento mensal de R$ 30 configurado). Os motores offline em CPU (Qwen3-TTS,
  F5-TTS, OmniVoice, Chatterbox, Kokoro) e o Edge Neural foram descartados por
  falta de interpretação dramática.
- **Personagem principal (ícone do canal):** **O Peregrino**
  (`preview/sala/peregrino.jpg`), interpretado pela voz **Fenrir**.
- **Sala de Exibição atualizada** (`https://ric-lab.github.io/ExpliCaF-/sala/`):
  apresenta `pedro-gemini-fenrir.mp4` (Pedro 35mm, 1:38, novo fecho impessoal sem
  “eu”), a arte oficial de **O Peregrino** e `arca.mp4` (referência de arte).
- **Edição conjunta**: [composicoes/pedro](../composicoes/pedro/index.html)
  ([skill HyperFrames](skills/hyperframes.md),
  [decisão 005](decisions/005-hyperframes-e-player.md)) continua disponível para
  integração das pranchas 35mm e do áudio oficial `Fenrir`.
- **Próximas entregas**: testar aparição/lip-sync com **O Peregrino** (e/ou
  criador em tela dividida / gancho+fecho) usando a voz **Fenrir** e produzir
  [Noé v2](editorial/noe-leitura.md) nesse mesmo padrão. Consultar também a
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
