D=/tmp/rv/hd; while [ ! -f $D/fait ]; do sleep 3; done; cp $D/fait $D/fait1; rm -f $D/fait
echo '{"plans":["i0","i5","z0"],"w":360,"ech":5,"decor":1}' > $D/job.tmp; mkdir -p $D/essai; mv $D/job.tmp $D/job.json; while [ ! -f $D/fait ]; do sleep 1; done; cp $D/fait $D/fait2
