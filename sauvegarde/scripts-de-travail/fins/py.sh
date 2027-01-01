#!/bin/bash
n=$(grep -c "" /tmp/fin/an.log); rm -f /tmp/fin/an/fait; echo "{\"py\":\"$1\"}" > /tmp/fin/an/job.json; for i in $(seq 60); do sleep 1.5; [ -f /tmp/fin/an/fait ] && break; done; tail -n +$((n+1)) /tmp/fin/an.log | grep "$2\|Error"
