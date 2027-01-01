# attend la fin (max $1 s)
for i in $(seq 1 $(($1/3))); do [ -f /tmp/pb/fait ] && [ $(ls /tmp/pb/*.npz 2>/dev/null|wc -l) = 0 ] && break; sleep 3; done; cat /tmp/pb/fait; ls /tmp/pb/*.jpg | wc -l
