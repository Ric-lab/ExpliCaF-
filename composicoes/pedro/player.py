"""Gera o player HTML offline padrão do projeto a partir de um MP4 renderizado.
Uso: python3 player.py renders/Explicafe-Pedro.mp4 SAIDA.html "Título" "Livro cap · 00:32"
O HTML tem o vídeo embutido: guarde-o na pasta privada, nunca no Git."""
import base64, subprocess, sys, tempfile
from pathlib import Path

mp4, saida, titulo, rotulo = sys.argv[1:5]
with tempfile.TemporaryDirectory() as t:
    m, c = Path(t) / 'm.mp4', Path(t) / 'c.jpg'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf', 'scale=432:768', '-crf', '24', '-c:a', 'aac', '-b:a', '160k', m], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2', '-i', m, '-frames:v', '1', c], check=True)
    b = lambda p: base64.b64encode(p.read_bytes()).decode()
    css = ("*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at top,#1d3b46,#041421 78%);color:#ffe6b0;"
           "font:15px system-ui;display:grid;place-items:center;min-height:100vh;min-height:100dvh}main{width:min(96vw,calc(56.25dvh - 60px),540px);"
           "text-align:center}header{display:flex;align-items:center;justify-content:space-between;padding:10px 4px}strong{font:italic 26px Georgia}"
           "span{font-size:13px}video{display:block;width:100%;aspect-ratio:9/16;background:#000;border-radius:14px;box-shadow:0 8px 30px #0006}"
           "p{color:#d6e3e5;margin:12px 0;font-size:14px}@media(orientation:landscape) and (max-height:500px){header,p{display:none}main{width:56.25dvh}}")
    Path(saida).write_text(
        '<!doctype html><html lang="pt-BR"><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1, viewport-fit=cover">'
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; media-src data:; img-src data:; style-src \'unsafe-inline\'">'
        f'<title>Explicafé · {titulo}</title><style>{css}</style><main><header><strong>Explicafé</strong><span>{rotulo}</span></header>'
        f'<video playsinline controls preload="metadata" aria-label="{titulo}" poster="data:image/jpeg;base64,{b(c)}" src="data:video/mp4;base64,{b(m)}"></video>'
        '<p>Toque em ▶ para assistir com som.</p></main></html>')
print(saida)
