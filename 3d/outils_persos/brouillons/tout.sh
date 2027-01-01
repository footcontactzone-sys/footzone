P='"plus":["/home/claude/footzone/3d/scenes/parle_essai.py"]'
fait(){ # plan, secondes, options, dossier final
 J="{\"plan\":\"$1\",\"tout24\":1,\"w\":1080,\"d\":$2,$3\"suite\":1,$P}"
 cd /home/claude/footzone/semaine1
 while [ "$(cat /tmp/pb/fait 2>/dev/null)" != ok ] || [ $(ls /tmp/pb/*.npz 2>/dev/null|wc -l) != 0 ]; do
  [ "$(cat /tmp/pb/fait 2>/dev/null)" = ok ] || pgrep -f "anim.py /tmp/pb city" >/dev/null || { echo "$J" > /tmp/pb/job.json; setsid nohup python3 anim.py /tmp/pb city >> /tmp/pb_an.log 2>&1 < /dev/null & echo atelier $(date +%T); }
  pgrep -f "anim.py /tmp/pb style" >/dev/null || { PETIT=1080 setsid nohup nice -n 5 python3 anim.py /tmp/pb style 0/1 >> /tmp/pb_st.log 2>&1 < /dev/null & echo style $(date +%T); }
  sleep 5
 done
 rm -rf $4; mkdir $4; cp /tmp/pb/*.jpg $4/; pkill -f "anim.py /tmp/pb"; sleep 2; }
fait p_parle 3.0 "" /tmp/fini_yanis
rm -rf /tmp/pb; mkdir /tmp/pb
fait p_gardien 4.2 '"voix":"/tmp/parle_gardien.json",' /tmp/fini_gardien; echo TOUT
