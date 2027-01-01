cd /home/claude/footzone/3d
for q in $1; do rm -f /tmp/r1_$q.jpg; timeout 1500 python3 scenes/recruteur1.py $q /tmp/r1_$q.jpg ${2:-1} ${3:-8} $4 2>&1 | grep "CROI\|contr\|rror\|line\|stylo\|plis\|Error\|Kill" ; done
