cd v_$1
for f in [0-9][0-9].mp3; do ffmpeg -y -loglevel error -i $f -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,atempo=1.65,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 44100 -ac 2 ${f%.mp3}.wav; done
