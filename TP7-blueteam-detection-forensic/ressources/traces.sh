#!/usr/bin/env bash
# TP7 : vérifie l'empreinte SHA-256 de la capture du TP (capture.pcapng, à côté de ce script).
# À utiliser dans la VM, après « cd ~/secu_tp && git pull ». Si le fichier manque, il le télécharge.
#
#   bash traces.sh
#
# Source : une capture de Chris Sanders (github.com/chrissanders/packets, libre d'usage en citant la
# source), renommée pour le TP. Une empreinte différente veut dire un fichier différent : ne
# l'utilisez pas, appelez-moi.
set -uo pipefail

ICI="$(cd "$(dirname "$0")" && pwd)"
f="$ICI/capture.pcapng"
URL=https://raw.githubusercontent.com/xavierdubruille/secu_tp/main/TP7-blueteam-detection-forensic/ressources/capture.pcapng
ATTENDU=3ef7a9011bcc2901080d3800d52fd5bb5cbcc1aeb8b5943bed3810868400aa58

if [ ! -s "$f" ]; then
  if ! curl -fsSL --retry 2 -m 120 -o "$f.part" "$URL"; then
    rm -f "$f.part"
    echo "ÉCHEC  capture.pcapng : téléchargement impossible ($URL). Appelez-moi."
    exit 1
  fi
  mv "$f.part" "$f"
fi

if [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$ATTENDU" ]; then
  echo "OK     $f (empreinte vérifiée)"
  echo "Ouvrez-le avec : wireshark $f &"
else
  echo "ÉCHEC  capture.pcapng : empreinte différente, ne l'utilisez pas. Appelez-moi."
  exit 1
fi
