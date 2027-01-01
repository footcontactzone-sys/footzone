# vp.sh : aperçu des deux poses
pkill -f "anim.py /tmp/pb"; rm -rf /tmp/pb; mkdir /tmp/pb; echo '{"plans":[{"plan":"v_lever","d":0.05},{"plan":"v_volee","d":0.05},{"plan":"v_foule","d":0.05}],"vue":1,"taille":540,"ech":4,"plus":["/home/claude/footzone/essais/volee/plans_volee.py"]}' > /tmp/pb/job.json
cd /home/claude/footzone/semaine1; setsid nohup python3 anim.py /tmp/pb city > /tmp/pb_an.log 2>&1 < /dev/null &
