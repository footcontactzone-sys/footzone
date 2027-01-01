python3 planches5.py essai $1 /tmp/e_$1.jpg $2 2>&1 | grep -v "render  \|^00:\|Warning\|_methods\|ret" | tail -14
