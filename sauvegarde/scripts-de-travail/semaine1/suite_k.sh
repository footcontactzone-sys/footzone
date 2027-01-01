while [ ! -f /tmp/s1/k1/file.fini ]; do sleep 3; done
sleep 40; cd /tmp/studio/semaine1; python3 anime.py range /tmp/s1/k1 c_clique; pkill -f "anim.py /tmp/s1/k1 style"
echo '{"masque":1,"plans":[{"plan":"c_match","n":1},{"plan":"c_ramene","n":1},{"plan":"c_clique","n":1}]}' > /tmp/s1/qk2.jsonl; rm -f /tmp/s1/k1/file.fini; /tmp/s1/file.sh /tmp/s1/k1 /tmp/s1/qk2.jsonl
pkill -f "anim.py /tmp/s1/k1 city"; python3 foule.py fait c_match c_ramene c_clique && python3 v_concours.py /home/claude/envoi/semaine/6-dimanche-concours-sans-voix.mp4 --sans-voix; echo FINI
