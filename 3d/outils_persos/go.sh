# go.sh '<json>' : relance l'atelier et le style, attend la fin
pkill -f "anim.py /tmp/pb"; sleep 1; rm -rf /tmp/pb; mkdir /tmp/pb; echo "$1" > /tmp/pb/job.json; cd /home/claude/footzone/semaine1
setsid nohup python3 anim.py /tmp/pb city > /tmp/pb_an.log 2>&1 < /dev/null &
echo "$1" | grep -q '"vue"' || (setsid nohup env PETIT=1080 nice -n 5 python3 anim.py /tmp/pb style 0/1 > /tmp/pb_st.log 2>&1 < /dev/null &)
