# Edição conjunta com HyperFrames

Para Codex, Claude Code e Antigravity. Cada vídeo é uma composição HTML em
`composicoes/<episodio>/`, editável por qualquer parceiro e renderizada em
MP4 **localmente** pelo [HyperFrames](https://github.com/heygen-com/hyperframes),
de código aberto e sem custo. Decisão em
[005](../decisions/005-hyperframes-e-player.md).

## O que fica onde

| Item | Onde |
| --- | --- |
| `index.html` (cenas, tempos, legendas, animação), `preparar.sh`, `ferramentas/`, `player.py` | GitHub |
| `assets/` (voz, fundo, pranchas), `renders/` | Pasta de produção, recriada por `preparar.sh` |
| Vídeo para avaliação (MP4 432 × 768) | `preview/sala/`, com link na prévia |

A voz vem do acervo cifrado. `preparar.sh` recria `assets/` a partir dele.

## Passo a passo

1. Restaure o acervo indicado no [LEIA-PRIMEIRO](../../LEIA-PRIMEIRO.md).
2. Na composição, rode `./preparar.sh /caminho/da/producao`. Exige Node 22,
   FFmpeg e Python com numpy e Pillow.
3. Desligue telemetria e checagens externas em todos os comandos:

   ```bash
   export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_NO_AUTO_INSTALL=1
   ```

   Se o Chrome não for encontrado, aponte `HYPERFRAMES_BROWSER_PATH`
   para o Chromium local.
4. Edite `index.html`. Mantenha legendas iguais ao roteiro aprovado e tempos
   tirados da tomada real. Rode `npm run check` e corrija todos os erros.
   Avisos de área segura e de legenda rápida devem ser revistos.
5. Olhe os quadros com `npm run snapshot` antes de renderizar.
6. `npm run render` grava `renders/Explicafe-<episodio>.mp4`.
7. Gere o player com `python3 player.py renders/... SAIDA.html "Título" "Livro cap · 00:32"`
   e entregue o HTML ao responsável no painel do seu ambiente. Se o painel
   recusar o tamanho, publique o MP4 em `preview/sala/` e atualize a página da
   sala. Ele não baixa vídeos nem opera comandos.

## Regras

- Nunca use `share`, `publish`, `open`, o estúdio na nuvem, o desktop app com
  envio de mídia, nem o conector HyperFrames da HeyGen: todos enviam mídia
  para fora. Tudo roda local.
- Nunca dar rosto a Deus, inclusive a Jesus nas pranchas.
- Um parceiro por composição de cada vez. Registre no PR quem está editando.
  Edições pequenas e commits frequentes facilitam a revisão dos diffs.
- Ao trocar a tomada, atualize os tempos de `data-start` e `data-duration`
  das cenas e legendas e a duração do `<audio id="voz">`.
