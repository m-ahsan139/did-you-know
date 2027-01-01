#!/bin/bash
# Puts today's finished MP4s on the `clips` branch (only the newest day is kept) and prints their links.
# Use: bash studio/host.sh /tmp/shorts/a.mp4 /tmp/shorts/b.mp4 ...
set -e
R=$(git -C "$(dirname "$0")" remote get-url origin);D=$(mktemp -d);cp "$@" "$D";cd "$D"
git init -q -b clips;git add .;git -c user.name="Daily Cricket" -c user.email=bot@users.noreply.github.com commit -qm "Clips $(TZ=Asia/Karachi date +%F)"
git push -qf "$R" clips;S=$(git rev-parse HEAD)
for f in *.mp4;do echo "https://raw.githubusercontent.com/m-ahsan139/did-you-know/$S/$f";done
