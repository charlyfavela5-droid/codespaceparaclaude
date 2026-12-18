# ORDEN-0028 · animático del anuncio principal (sin GPU, sin voz). Avatar IA = muestra interna.
import subprocess, os, json
AD=json.load(open('audio_durs.json'))
B="/workspaces/codespaceparaclaude/clientes/alberto/"
L=B+"harness_regenerar/limpias/"; R=B+"de_alberto/"
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# (fuente, ini, dur, tipo, texto)
T=[(L+"escena3.mp4",0,3,"v","¿Te falta un diente?"),
   (L+"escena2.mp4",0,3.5,"v","Soy la Dra. Ángeles\nVeneers Dental Nogales"),
   (L+"escena3.mp4",3,3.5,"v","¿Duele? ¿Cuánto cuesta?\n¿Cuánto tarda?"),
   (R+"escena2.mp4",1,3,"h","Mándame WhatsApp"),
   (R+"escena3.mp4",1,4,"h","Te mando videos míos\nresolviendo tus dudas"),
   (L+"escena2.mp4",3.5,3,"v","Con calma,\nsin presión"),
   (L+"escena3.mp4",4,4,"v","Implante desde $12,500"),
   (R+"escena2.mp4",4,3,"h","Corona aparte.\nTotal en valoración"),
   (None,0,4,"c","Escríbeme por WhatsApp\ny resolvemos tu duda primero\n\n631 165 1910")]
def dt(txt,i,y,size):
    open(f"t{i}_{abs(hash(y))%999}.txt","w").write(txt)
    return f"drawtext=fontfile={F}:textfile=t{i}_{abs(hash(y))%999}.txt:fontsize={size}:fontcolor=white:borderw=4:bordercolor=black@0.85:line_spacing=12:x=(w-text_w)/2:y={y}"
parts=[]
DUR=[]
for i,(src,ss,d,k,txt) in enumerate(T):
    d=round(AD[i]+0.4,2); DUR.append(d)
    out=f"s{i}.mp4"
    tag=dt("ANIMÁTICO INTERNO · avatar IA · no pautable",i,"60",30) if k!="c" else ""
    if k=="v": vf="scale=1080:1920,setsar=1,"
    elif k=="h": vf="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1,"
    else: vf=""
    main=dt(txt,i,"h*0.80" if k!="c" else "(h-text_h)/2",58 if k!="c" else 52)
    vf+=("tpad=stop_mode=clone:stop_duration=4," if k!="c" else "")+main+("," + tag if tag else "")
    if k=="c":
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i",f"color=c=0x0b3d3a:s=1080x1920:d={d}:r=30","-vf",vf,"-pix_fmt","yuv420p",out]
    else:
        cmd=["ffmpeg","-v","error","-y","-ss",str(ss),"-i",src,"-vf",vf,"-t",str(d),"-r","30","-an","-pix_fmt","yuv420p",out]
    subprocess.run(cmd,check=True); parts.append(out)
open("lista.txt","w").write("".join(f"file '{p}'\n" for p in parts))
for i,d in enumerate(DUR):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"a{i}.mp3","-af",f"adelay=150:all=1,apad=whole_dur={d}","-t",str(d),"-ar","44100","-ac","1",f"p{i}.wav"],check=True)
open("alista.txt","w").write("".join(f"file 'p{i}.wav'\n" for i in range(len(DUR))))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-i","alista.txt","-c","copy","voz.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-i","lista.txt","-i","voz.wav","-map","0:v","-map","1:a","-shortest","-c:v","libx264","-crf","20","-c:a","aac","-b:a","128k","veneers_01_anuncio_ANIMATICO_v2_con_voz.mp4"],check=True)
# vista rápida: ligero 540x960
subprocess.run(["ffmpeg","-v","error","-y","-i","veneers_01_anuncio_ANIMATICO_v2_con_voz.mp4","-vf","scale=540:960","-c:v","libx264","-crf","26","-preset","veryfast","-c:a","aac","-b:a","96k","-movflags","+faststart","vista_rapida_veneers_01_v2.mp4"],check=True)
