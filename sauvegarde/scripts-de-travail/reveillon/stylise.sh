# met en style au fil de l'eau ; garde l'image, efface le calcul brut (35 Mo chacun)
D=$1; cd /tmp/studio/concours3d
while true; do nice -n 10 python3 atelier.py $D style >> $D/style.log 2>&1; for j in $D/*.jpg; do b=${j%.jpg}; [ -f $b.exr ] && [ $j -nt $b.pkl ] && rm -f $b.exr $b.pkl; done; [ -f $D/fini ] && [ -z "$(ls $D/*.pkl 2>/dev/null)" ] && break; sleep 5; done; echo TERMINE >> $D/style.log
