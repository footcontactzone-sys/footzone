# essai.sh "[14,30]" plan
rm -rf /tmp/pb; mkdir /tmp/pb; echo "{\"plan\":\"$2\",\"tout24\":1,\"images24\":$1,\"w\":1080,\"d\":${3:-3.0},\"plus\":[\"/home/claude/footzone/3d/scenes/parle_essai.py\"]}" > /tmp/pb/job.json
bash /tmp/an.sh 2>&1 | grep -v "^Fra\|Saved"; cd /home/claude/footzone/semaine1; PETIT=1080 python3 anim.py /tmp/pb style 0/1 & sleep 1; while [ $(ls /tmp/pb/*.npz 2>/dev/null|wc -l) -gt 0 ]; do sleep 2; done; pkill -f "pb style"; echo FINI
