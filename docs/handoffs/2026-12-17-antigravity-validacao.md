# EF-008 · Validação na segunda ferramenta e revisão editorial de Pedro e Noé

Google Antigravity · `trabalho/piloto-curto` · Base `f09cb3d`.

## Acessos e restauração privada

- **GitHub** · Acesso confirmado via `gh` na conta `Ric-lab` (repositório
  `Ric-lab/ExpliCaF-`, branches `trabalho/piloto-curto` e `acervo-001`,
  PRs #1 e #2 abertos).
- **Google Drive** · Acesso confirmado via `gdrive` à pasta `Explicafé`
  com os dois arquivos de áudio originais (`To chatgpt.m4a` e `To chatgpt 2.m4a`).
- **Acervo 001** · Clonado da branch `acervo-001` (commit `31d57d786dbb03bc7efc12373cc7462ae4256018`),
  descriptografado em diretório privado fora do checkout com `umask 077`,
  SHA-256 de `producao.zip` conferido (`e8fdc27d...47eac`) e integridade
  interna validada integralmente por `sha256sum -c SHA256SUMS`.

## Validação da montagem em outra ferramenta (Antigravity)

- **Ambiente Linux x86-64** · 4 vCPUs, 15 GiB RAM, 84 GB livres. Instalados
  FFmpeg 6.1.1 (`libx264`), `fonts-urw-base35` (`P052-Italic.otf`),
  `LiberationSans-Bold.ttf`, `libseccomp2` e ambiente virtual Python 3.12
  (`Pillow`, `numpy`, `scipy`, `praat-parselmouth`, `faster-whisper`).
- **Síntese offline (binário e pesos)** · `qwen3-tts-cli` compilado a partir
  dos fontes de `scratch/tts/qwen3-tts.cpp` (GGML + CMake Release, 100% sem
  erros). Pesos públicos baixados e verificados por SHA-256 via
  `continuidade/restaurar.py --baixar` (Qwen3-TTS 0.6B/1.7B Base GGUF,
  `faster-whisper-small` e Chatterbox ONNX). Validação
  `continuidade/produzir.py --teste` aprovada sob `seccomp`
  (`Referência e piloto acessíveis. Rede bloqueada.`, referência E `52,95 s`
  e piloto `30,00 s`).
- **Remontagem `--arca` offline** · Executada via `continuidade/produzir.py --arca`
  sob bloqueio de rede `seccomp` (`guard.py`). Saída auditada com `ffprobe`:
  - Vídeo: H.264, 720 × 1280, 30 fps, 900 quadros, 30,000 s exatos
    (11.740.272 bytes; original do acervo: 11.748.863 bytes).
  - Áudio: AAC 48 kHz, 2 canais, 1408 quadros.
  - Player offline `Explicafe-Arca.html`, `mobile.mp4` e `cover.jpg` gerados
    e conferidos visualmente (fontes, contraste de legendas e enquadramento
    preservados).
- **Privacidade** · Nenhum arquivo de áudio, vídeo, player com áudio embutido,
  imagem privada ou chave foi adicionado ao repositório Git.

## Revisão editorial · Pedro e Noé

- [Pedro e a confiança](../editorial/pedro-leitura.md) (Mt 14,22–33) revisado
  à luz de [fidelidade bíblica](../skills/fidelidade-biblica.md),
  [roteiros](../skills/roteiros.md), [piloto curto](../skills/piloto-curto.md)
  e [direção artística](../editorial/README.md):
  - Corrigida a abertura da ação para preservar a iniciativa de Pedro em
    Mt 14,28–29 (“Pedro pede pra ir até Jesus sobre a água. Jesus diz: vem.
    Ele sai do barco e começa a andar.”) e eliminar a repetição de “Jesus”
    na mesma frase.
  - Nota editorial estruturada em **Texto bíblico**, **Reflexão do narrador**
    e **Direção visual (ilustração)**, reforçando o enquadramento na mão
    estendida e na reação de Pedro sem dar rosto a Deus.
- [Por que Noé ainda esperou?](../editorial/noe-leitura.md) (Gn 8,8–19)
  comparado com Pedro: pergunta com nome bíblico, desenvolvimento enxuto,
  resposta ligada ao texto e reflexão pessoal claramente separada. Nota
  editorial padronizada nas mesmas três categorias.

## Testes

- `python3 -m unittest discover -s tests -v`: 7/7 testes aprovados.

## Próximo passo

1. Gerar novas tomadas vocais offline (referência E, Qwen3-TTS 1.7B Q8, com
   nuances naturais) para os textos revisados de [Pedro](../editorial/pedro-leitura.md)
   e [Noé](../editorial/noe-leitura.md), com transcrição offline via Whisper
   para conferir dicção.
2. Gerar artes cinematográficas no estilo de Noé para o teste editorial de
   Pedro (mão estendida e reação de Pedro, sem dar rosto a Deus) em pasta
   privada separada, montar o MP4 vertical + player HTML offline e submeter
   à escuta e revisão do responsável.
3. Em paralelo, manter EF-004/EF-005 (cotejo CNBB/NABRE e decisão sobre
   divisão de EP-02) e EF-002 (ativação administrativa do GitHub Pages).
