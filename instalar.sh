#!/bin/bash
# Prepara un espacio nuevo. Uso: bash instalar.sh   (tarda unos minutos la primera vez)
set -e; R="$(cd "$(dirname "$0")" && pwd)"
[ -e /home/claude/canal ] || { mkdir -p /home/claude; ln -s "$R" /home/claude/canal; }
pip install --break-system-packages -q sherpa-onnx soundfile scipy librosa opencv-python-headless pillow playwright numpy cairocffi num2words mido 2>&1 | tail -1
cd /home/claude/canal; mkdir -p voces/whisper voces/wsm voces/st3
[ -f voces/st3/voice.bin ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C voces/st3 --strip-components=1
U=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
[ -f voces/whisper/base-encoder.onnx ] || { curl -sL $U/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C voces/whisper --strip-components=1 --wildcards '*base-encoder.onnx' '*base-decoder.onnx' '*base-tokens.txt'; }
[ -f voces/wsm/small-encoder.int8.onnx ] || { curl -sL $U/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C voces/wsm --strip-components=1 --wildcards '*small-encoder.int8.onnx' '*small-decoder.int8.onnx' '*small-tokens.txt'; }
command -v fluidsynth >/dev/null || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q fluidsynth >/dev/null 2>&1; } || echo "AVISO: falta fluidsynth (música)"
[ -f voces/sf/GeneralUser-GS.sf2 ] || { mkdir -p voces/sf; T=$(mktemp -d); git clone -q --depth 1 https://github.com/mrbumpy409/GeneralUser-GS $T/g; cp $T/g/GeneralUser-GS.sf2 $T/g/documentation/LICENSE.txt voces/sf/; rm -rf $T; }
command -v google-chrome >/dev/null || python3 -m playwright install chromium
fc-list | grep -qi "poppins-bold" || { mkdir -p ~/.fonts; for w in Bold SemiBold Medium Regular ExtraBold Black; do curl -sfL -o ~/.fonts/Poppins-$w.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-$w.ttf; done; fc-cache -f; fc-list | grep -qi "poppins-bold" || echo "AVISO: falta la tipografía Poppins"; }
command -v ffmpeg >/dev/null || echo "AVISO: falta ffmpeg"
python3 -c "import sys;sys.path.insert(0,'kit');import voces;print('voces listas:',list(voces.VOCES))"
