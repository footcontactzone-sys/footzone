#!/bin/bash
# zoomv.sh PLAN VT CADRE [taille]
timeout 300 /tmp/fin/vue.sh "{\"plans\":[{\"plan\":\"$1\",\"d\":2.2,\"vt\":$2}],\"cadre\":$3,\"vue\":1,\"taille\":${4:-540},\"w\":810}"; cp /tmp/fin/an/vue_$1.jpg /tmp/fin/an/v.jpg
