while [ ! -f /tmp/s1/t1/fait ]; do sleep 3; done
sleep 30; cd /tmp/studio/semaine1; python3 anime.py range /tmp/s1/t1 t_enzo t_fin t_paix > /tmp/s1/t1/range.txt 2>&1
rm -f /tmp/s1/t1/file.fini; /tmp/s1/file.sh /tmp/s1/t1 /tmp/s1/qm9.jsonl
