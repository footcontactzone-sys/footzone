cd /tmp/studio/blinde7
for q in 'a_gard0 2.4' 'a_debut 3.75' 'a_bonnet 2.23' 'a_bonnet2 2.45' 'a_claq 1.75' 'a_yanis 1.62' 'a_yanis2 2.17'; do n=${q% *}
 [ -f /tmp/b7/film/$n.ok ] && continue; /tmp/b7/at.sh city; ECH=3 ./anime7.sh "$q"; while [ ! -f /tmp/b7/at/fait ]; do sleep 3; pgrep -f "anim.py /tmp/b7/at" >/dev/null || break; done; [ -f /tmp/b7/at/fait ] || { echo MORT $n; /tmp/b7/at.sh city; ECH=3 ./anime7.sh "$q"; while [ ! -f /tmp/b7/at/fait ]; do sleep 3; done; }
 for f in /tmp/b7/at/${n}_*.npz /tmp/b7/at/${n}_*.pkl /tmp/b7/at/${n}_base.exr; do ln -sf $f /tmp/b7/fi/; done; GARDE=1 python3 style7.py /tmp/b7/fi > /tmp/b7/style.log 2>&1; python3 film7.py /tmp/b7/fi /tmp/b7/film $n 2>&1 | grep "NET\|Error" && touch /tmp/b7/film/$n.ok && rm -f /tmp/b7/at/${n}_*.npz /tmp/b7/fi/${n}_*.npz; date +%T
done; echo TOUT
