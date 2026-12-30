import subprocess, os
base="/home/hatch/workspace/your_files/explicafe-primeiro-domingo/v8"
v6="/home/hatch/workspace/your_files/explicafe-primeiro-domingo/v6"
os.makedirs(base, exist_ok=True)
papiro=os.path.join(base,"papiro.png")
clips={
 "vela": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-0014b3bf-32da-4e01-b7f7-f0470803cbfe.mp4",
 "livros": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-c50bce83-d8ef-4efc-baee-1cbc93d241a9.mp4",
 "porta": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-4f56fbc6-01db-4483-9d27-f3454c5e9ae8.mp4",
 "vigia": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-544dbfe5-e291-4bc8-b6cc-528e4cace293.mp4",
 "sol": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-616c2dc3-008d-4f35-9154-9f4b6b1bbc01.mp4",
 "estrela": "/home/hatch/workspace/imagine_media/media-generation-v-deo-curto-e-cinematogr-fico-0-45095ff2-b4b8-43b3-a8ef-710dbe608f05.mp4",
}
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font_serif="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
# (clip_key, dur, verse_lines, ref, zoom)
parts_info=[]
# intro, no papyrus
parts_info.append(("vela", 13.38, ["1o Domingo do Advento"], "", False, False))
# Year A
parts_info += [
 ("sol", 6.26, ["Vinde, subamos ao monte do Senhor,", "Ele julgara entre as nacoes,", "e converterao as espadas em arados."], "Is 2,3-4", False, True),
 ("porta", 6.26, ["Alegrei-me quando me disseram:", "Vamos a casa do Senhor."], "Sl 122,1", True, True),
 ("vela", 6.26, ["Ja e hora de despertardes do sono.", "A noite e passada, e o dia e chegado."], "Rm 13,11-12", False, True),
 ("vigia", 6.26, ["Vigiai, pois, porque nao sabeis", "a que hora ha de vir o vosso Senhor."], "Mt 24,42", True, True),
]
# Year B
parts_info += [
 ("sol", 6.71, ["Oh! Se fendesses os ceus, e descesses."], "Is 64,1", True, True),
 ("livros", 6.71, ["Restaura-nos, o Deus,", "faze resplandecer o teu rosto,", "e seremos salvos."], "Sl 80,3", False, True),
 ("vela", 6.71, ["Nenhum dom vos falte,", "esperando a manifestacao", "de nosso Senhor Jesus Cristo."], "1Cor 1,7", True, True),
 ("vigia", 6.71, ["Vigiai, pois, porque nao sabeis", "quando vira o senhor da casa.", "O que vos digo, digo a todos: Vigiai!"], "Mc 13,35-37", False, True),
]
# Year C
parts_info += [
 ("livros", 6.31, ["Farei brotar a Davi", "um Renovo de justica."], "Jr 33,15", True, True),
 ("porta", 6.31, ["Faze-me saber os teus caminhos, Senhor;", "ensina-me as tuas veredas."], "Sl 25,4", False, True),
 ("vela", 6.31, ["O Senhor vos aumente,", "e faca crescer em amor", "uns para com os outros."], "1Ts 3,12-13", True, True),
 ("estrela", 6.31, ["Olhai para cima e levantai", "as vossas cabecas,", "porque a vossa redencao esta proxima."], "Lc 21,28", False, True),
]
# closing, no papyrus
parts_info.append(("livros", 14.98, ["Ano A: prontos - Ano B: vigiai", "Ano C: levantem a cabeca"], "", True, False))

video_parts=[]
for idx,(clipkey,dur,lines,ref,zoom,is_papyrus) in enumerate(parts_info):
    tf=os.path.join(base, f"t{idx}.txt")
    with open(tf,"w",encoding="utf-8") as f:
        f.write("\n".join(lines+([ref] if ref else [])))
    out=os.path.join(base, f"part{idx}.mp4")
    video_parts.append(out)
    scale="scale=1536:864,crop=1280:720,setsar=1,fps=30" if zoom else "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30"
    if is_papyrus:
        # overlay papyrus at y=320, then drawtext in dark brown on it, y=350
        draw=f"drawtext=fontfile={font_serif}:textfile={tf}:fontsize=30:fontcolor=0x3d2310:line_spacing=10:x=(w-text_w)/2:y=350"
        fc=f"[0:v]{scale}[v0];[v0][1:v]overlay=80:320[v1];[v1]{draw}[v]"
        cmd=["ffmpeg","-y","-stream_loop","1","-i",clips[clipkey],"-i",papiro,"-filter_complex",fc,"-map","[v]","-c:v","libx264","-preset","veryfast","-crf","23","-an","-t",str(dur),out]
    else:
        draw=f"drawtext=fontfile={font}:textfile={tf}:fontsize=48:fontcolor=white:borderw=2:bordercolor=black:box=1:boxcolor=black@0.55:boxborderw=18:x=(w-text_w)/2:y=520"
        fc=f"[0:v]{scale},{draw}[v]"
        cmd=["ffmpeg","-y","-stream_loop","1","-i",clips[clipkey],"-filter_complex",fc,"-map","[v]","-c:v","libx264","-preset","veryfast","-crf","23","-an","-t",str(dur),out]
    print("building video",idx,clipkey,dur, flush=True)
    r=subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode!=0:
        print(r.stdout[-2000:]); print(r.stderr[-2000:]); raise SystemExit(1)

# concat video-only
with open(os.path.join(base,"concat_v.txt"),"w") as f:
    for s in video_parts: f.write(f"file '{s}'\n")
video_only=os.path.join(base,"video_only.mp4")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(base,"concat_v.txt"),"-c","copy",video_only], check=True)
# concat audio continuously, re-encode once (no per-reading cuts, so no stutter)
with open(os.path.join(base,"concat_a.txt"),"w") as f:
    for a in ["seg1.mp3","seg2.mp3","seg3.mp3","seg4.mp3","seg5.mp3"]:
        f.write(f"file '{os.path.join(v6,a)}'\n")
audio=os.path.join(base,"audio_full.m4a")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(base,"concat_a.txt"),"-c:a","aac","-b:a","128k",audio], check=True)
outfinal="/home/hatch/workspace/your_files/explicafe-primeiro-domingo/explicafe-v8-papiro.mp4"
r=subprocess.run(["ffmpeg","-y","-i",video_only,"-i",audio,"-c:v","copy","-c:a","aac","-shortest",outfinal], capture_output=True, text=True)
print(r.stderr[-500:])
print("done", outfinal)
