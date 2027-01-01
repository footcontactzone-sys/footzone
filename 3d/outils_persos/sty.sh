# sty.sh dossier : style seul, à partir des npz gardés
cd /home/claude/footzone/semaine1; rm -rf $1_s; cp -r $1 $1_s; touch $1_s/FINI; PETIT=1080 python3 anim.py $1_s style 0/1 > $1_s.log 2>&1 & 
PETIT=1080 python3 /dev/null; wait; tail -2 $1_s.log
