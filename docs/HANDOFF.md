# Ponto de retomada

A [identidade editorial](editorial/README.md) está documentada. O
[mapa inicial](editorial/episodios-iniciais.md) é provisório. O
[TODO](todo.json) registra as prioridades.

**Próximo passo** · EF-008. Montagem offline da Arca validada em segunda
ferramenta por Antigravity ([registro](handoffs/2026-12-17-antigravity-validacao.md))
e estrutura do MP4 conferida por MediaInfo. Na frente de [Pedro](editorial/pedro-leitura.md):
- Claude Code gerou sete tomadas offline na pasta privada ([registro da voz](handoffs/2026-12-17-pedro-voz.md), acervo-002) e entregou um rascunho com a tomada G ao responsável para parecer sobre voz, ritmo e “afundar”.
- Antigravity testou clonagem offline (Qwen3-TTS, F5-TTS pt-BR, OmniVoice
  pt-BR e Chatterbox V3 pt-BR); após avaliação do responsável, o projeto
  passou a avaliar **vozes nativas pt-BR** sem clonagem via **Kokoro v1.0
  ONNX** (Apache 2.0, offline, alinhado à ADR 003). Publicado na **Sala de
  Exibição** (`https://ric-lab.github.io/ExpliCaF-/sala/`) o vídeo completo
  de Pedro ([roteiro 60 s](editorial/pedro-60s.md), 1:10, 16 cenas
  **fotorrealistas 35mm** sem rosto divino e **novo fecho impessoal sem
  primeira pessoa “eu”**) com seletor instantâneo entre `pm_alex`, `pm_santa`
  e `pf_dora`. O responsável informou que eventualmente vai querer aparecer
  em vídeo (não precisa ser já).
- **Edição conjunta**: o vídeo do Pedro também tem composição editável em
  [composicoes/pedro](../composicoes/pedro/index.html) ([skill HyperFrames](skills/hyperframes.md),
  [decisão 005](decisions/005-hyperframes-e-player.md)), ainda com pranchas
  provisórias por código — próximo passo de integração: levar as pranchas
  fotorrealistas 35mm do Antigravity e `take_N1.wav` para a composição via
  novo acervo cifrado.
- **Aguarda o responsável**: parecer sobre `Explicafe-Pedro-v2.html` (voz
  natural sem PSOLA e fotorrealismo 35mm alinhado a Noé) e rascunho G; em
  seguida, gerar nova tomada limpa de [Noé v2](editorial/noe-leitura.md) com
  a janela `35–45 s`. Entregas sempre em player HTML. Consultar o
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
