while pgrep -f recruteur1.py >/dev/null || [ $SECONDS -lt 20 ]; do free -m | awk '/Mem|Swap/{printf "%s ",$3} END{print ""}'; sleep 5; done | sort -n | tail -1
