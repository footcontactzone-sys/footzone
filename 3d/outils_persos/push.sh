cd /home/claude/footzone; git add 3d; git reset -q -- '*__pycache__*'; git commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>"; git pull -q --rebase --autostash origin studio; git push -q origin HEAD:studio; git log --oneline -1; git ls-remote origin studio
