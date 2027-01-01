cd /home/claude/footzone/3d
timeout 1500 python3 scenes/recruteur1.py main /tmp/r1_main.jpg .5 10 garde; echo FINI main
timeout 3000 python3 scenes/recruteur1.py carnet /tmp/r1_carnet.jpg .5 10; echo FINI carnet
