#!/usr/bin/env bash
# Monta assets/ a partir da pasta privada de produção (acervo-002 extraído).
# Uso: ./preparar.sh /caminho/para/producao
set -euo pipefail
umask 077
PRODUCAO="${1:?Informe a pasta de produção extraída do acervo}"
AQUI="$(cd "$(dirname "$0")" && pwd)"
A="$AQUI/assets"
mkdir -p "$A/arte" "$A/som"
if [ ! -f "$A/gsap.min.js" ]; then
  T="$(mktemp -d)"
  (cd "$T" && npm install --silent --no-audit --no-fund gsap@3.15.0 >/dev/null)
  cp "$T/node_modules/gsap/dist/gsap.min.js" "$A/"
  rm -rf "$T"
fi
python3 "$AQUI/ferramentas/arte.py" "$A/arte"
ffmpeg -v error -y -i "$PRODUCAO/continuidade/pedro/G.wav" \
  -af aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 "$A/som/voz.wav"
ffmpeg -v error -y -filter_complex "anoisesrc=d=32.4:c=pink:r=48000:a=0.5,lowpass=f=700,highpass=f=120,volume='if(between(t,4.2,22),0.10,0.03)':eval=frame,afade=t=in:d=1,afade=t=out:st=30.5:d=1.9[v];sine=f=110:d=32.4:r=48000,volume=0.05[s1];sine=f=164.8:d=32.4:r=48000,volume=0.03[s2];sine=f=246.9:d=32.4:r=48000,volume=0.02[s3];[s1][s2][s3]amix=inputs=3:normalize=0,tremolo=f=0.15:d=0.4,lowpass=f=900,volume='if(gt(t,27),1.8,1)':eval=frame,afade=t=in:d=2,afade=t=out:st=30.6:d=1.8[p];[v][p]amix=inputs=2:normalize=0,aformat=channel_layouts=stereo" \
  -ar 48000 "$A/som/fundo.wav"
echo "assets prontos em $A"
