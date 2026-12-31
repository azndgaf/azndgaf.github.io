# video.sh nome cor1 cor2 : junta os quadros sobre um fundo so para ver
ffmpeg -y -loglevel error -f lavfi -i "gradients=s=1240x800:c0=$2:c1=$3:x0=620:y0=0:x1=620:y1=800:d=4:r=30:speed=0.00001" -framerate 30 -i $1_q/%03d.png -filter_complex "[0][1]overlay=0:0:shortest=1,format=yuv420p" -c:v libx264 -crf 16 -movflags +faststart $1.mp4
