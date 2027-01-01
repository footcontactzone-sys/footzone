cd /tmp/studio/semaine1
printf '%s\n' recruteur daronne annee2027 daron tribunal concours | xargs -P2 -I{} sh -c 'python3 v_{}.py /tmp/s1/brouillons/{}.mp4 --sans-voix > /tmp/s1/brouillons/{}.txt 2>&1; echo fait {}'
echo TOUT
