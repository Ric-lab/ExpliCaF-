# EF-008 · Piloto privado de Pedro (Mt 14,22–33) e nova voz de Noé

Google Antigravity · `trabalho/piloto-curto` · Base `a835a79`.

## Produção offline (em diretório privado fora do Git)

Toda a síntese vocal, transcrição e renderização ocorreu localmente sob
bloqueio de rede `seccomp` (`guard.py`). Nenhum áudio, vídeo, player com
áudio embutido, prancha privada ou chave foi incluído no repositório.

### 1. Novas tomadas vocais offline (referência E · Qwen3-TTS 1.7B Base Q8)

- **Pedro (`producao-pedro/take1.wav`)** · `31,02 s` brutos (`RTF 3.75x`,
  pico `4,77 GB` RAM). Auditoria com Whisper offline (`faster-whisper-small`,
  `local_files_only=True`): `avg_logprob = -0.26`, **100% das palavras
  reconhecidas sem omissões ou desvios** em todas as 11 frases do roteiro
  [pedro-leitura.md](../editorial/pedro-leitura.md).
- **Noé v2 (`producao-noe-v2/take1.wav`)** · `27,18 s` brutos (`RTF 3.63x`,
  pico `4,51 GB` RAM). Auditoria com Whisper offline (`avg_logprob = -0.19`):
  texto quase integralmente claro, mas com `1,86 s` de silêncio inicial e
  possível desvio de dicção em “Noé soube esperar” (transcrito como “Noé é
  sobre esperar”). Recomenda-se nova tomada completa antes de montar a v2 de Noé.

### 2. Arte cinematográfica de Pedro (direção artística de Noé)

- Geradas duas pranchas verticais `832×1248` (`3×3` e `2×2`, 13 quadros)
  em pintura cinematográfica realista (mar agitado noturno, madeira molhada,
  chuva, transição para luz dourada), guardadas em pasta privada separada
  (`producao-pedro/arte/`), preservando intactas as duas pranchas da Arca.
- **Regra permanente verificada em todos os quadros** · Nenhum rosto de
  Deus/Jesus em nenhum plano; o resgate é enquadrado pela mão estendida
  entrando de fora do quadro segurando o pulso de Pedro, com o rosto e as
  reações de Pedro em foco.

### 3. Mixagem, nuances vocais e montagem de `Explicafe-Pedro`

- **Voz e nuances** · Limpeza espectral, EQ de presença e contorno de pitch
  no Praat mapeado aos timestamps reais do Whisper (subida inquisitiva na
  abertura, leveza em “vem”, queda tensa em “Bate o medo”, pausa dramática
  antes de “Repara na ordem”, pico expressivo em “antes” e tom próximo no
  fecho).
- **Trilha e som originais** · Acordes sintetizados localmente (Ré menor
  tempestuoso resolvendo em Fá maior luminoso no resgate), vento/mar em
  estéreo e corte seco de trilha antes de “Repara na ordem”.
- **Vídeo e player offline** · 16 planos com `zoompan`, chuva nos planos da
  tempestade, partículas douradas no resgate/fecho, legendas sincronizadas
  (`LiberationSans-Bold` + `P052-Italic`) e card final `Explicafé · MATEUS 14,22–33`.
- **Auditoria `ffprobe` (`Explicafe-Pedro.mp4`)**:
  - Vídeo: H.264, `720×1280`, `30 fps`, `900 quadros`, `30,000 s` exatos (`11.348.288 bytes`).
  - Áudio: AAC `48 kHz`, 2 canais, `1408 quadros`, `loudnorm -16 LUFS`.
  - Derivados: `mobile.mp4` (`432×768`, `2,8 MB`), `cover.jpg` e player
    autocontido `Explicafe-Pedro.html` (`3,7 MB`, CSP `default-src 'none'`).
- **Conferência visual** · Inspecionados os quadros de abertura (`0,50 s`),
  resgate da mão estendida (`20,50 s`) e encerramento (`29,40 s`): legibilidade,
  contraste, enquadramento e ausência de rosto divino confirmados.

## Testes

- `python3 -m unittest discover -s tests -v`: 7/7 testes aprovados.

## Próximo passo

1. Compartilhar `Explicafe-Pedro.html` com o responsável por canal privado
   autorizado para escuta, avaliação das nuances vocais e aprovação visual.
2. Gerar nova tomada completa de [Noé v2](../editorial/noe-leitura.md) para
   corrigir o trecho “Noé soube esperar” e montar a v2 da Arca se aprovado.
3. Registrar o retorno do responsável sobre ritmo, emoção vocal e continuidade
   para fechar EF-008.
