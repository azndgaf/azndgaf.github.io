#!/usr/bin/env python3
# Traz a abertura aprovada (branch campo, campo/menu/abertura) para assets/abertura e faz só os ajustes que o jogo precisa. Uso: abertura.py pasta_de_origem pasta_do_jogo
import sys, re, shutil, pathlib
de, jogo = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); para = jogo / 'assets/abertura'; para.mkdir(parents=True, exist_ok=True)
for f in list(de.glob('*.webp')) + list(de.glob('*.mp4')) + list(de.glob('*.mp3')) + list(de.glob('*.opus')): shutil.copy2(f, para / f.name)
s = (de / 'index.html').read_text(encoding='utf-8')
def t(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
# fontes: as nossas cópias, sem pedir nada ao Google
s, n = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^"]*">', '', s); assert n == 1
fontes = ''.join('@font-face{font-family:"%s";font-weight:%s;font-display:swap;src:url(../fontes/%s) format("woff2")}' % x for x in [('Big Shoulders Display', 700, 'big-shoulders-display-latin-700-normal.woff2'), ('Big Shoulders Display', 900, 'big-shoulders-display-latin-900-normal.woff2'), ('Barlow Condensed', 500, 'barlow-condensed-latin-500-normal.woff2'), ('Barlow Condensed', 600, 'barlow-condensed-latin-600-normal.woff2'), ('Barlow', 400, 'barlow-latin-400-normal.woff2'), ('Barlow', 500, 'barlow-latin-500-normal.woff2')])
t('<style>:root{', '<style>' + fontes + ':root{')
t('<script type="module">\nimport * as T', '<script>window.JOGO=1</script>\n<script type="module">\nimport * as T')
# efeitos gravados: vão em opus (0,6 MB) no lugar do flac (4,2 MB); converta antes com: ffmpeg -i fx-X.flac -c:a libopus -b:a 160k fx-X.opus
t("fetch('fx-abertura.flac')", "fetch('fx-abertura.opus')"); t("fetch('fx-titulo.flac')", "fetch('fx-titulo.opus')")
# o clique de começar avisa o jogo, que segura a promessa do fim
t("$('#toca').onclick=()=>{ABERTURA.toca();", "$('#toca').onclick=()=>{const fim=ABERTURA.toca();parent!==window&&parent.__abertura&&parent.__abertura.tocando(fim);")
# em que ponto está (para o jogo saber quando pode trabalhar pesado) e a música que some ao entrar
t('window.ABERTURA={titulo,', "window.ABERTURA={titulo,get fase(){return viva?(tu<ESC1-1.2?'letras':'filme'):t0?($('#tit').classList.contains('on')?'titulo':'artes'):'espera'},cala(s=2){if(!ac)return;const n=ac.currentTime;if(vm){vm.gain.cancelScheduledValues(n);vm.gain.setValueAtTime(vm.gain.value,n);vm.gain.linearRampToValueAtTime(0,n+s);}setTimeout(()=>ac.close().catch(()=>{}),s*1000+150);},")
t('H esconde tudo da tela. Aperte de novo para voltar.', 'H mostra e esconde os comandos. V troca a câmera.')
(para / 'index.html').write_text(s, encoding='utf-8'); print('abertura pronta em', para, sum(f.stat().st_size for f in para.iterdir()) // 1024, 'KB')
