# attend N images dans /tmp/pb (max 580 s)
for i in $(seq 1 116); do [ -d "$1" ] && break; sleep 5; done; ls /tmp/pb/*.jpg 2>/dev/null| wc -l; cat /tmp/tout.log
