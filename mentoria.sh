#!/usr/bin/env bash
# Execute a partir da raiz com o ambiente Python do Hermes ativo.
set -eu
cd "$(dirname "$0")"
case "${1:-}" in
  01-ubuntu|02-antes|03-depois|04-cenario) arquivo="laboratorio/perguntas/$1.txt" ;;
  *) echo 'Escolha 01-ubuntu, 02-antes, 03-depois ou 04-cenario.'; exit 2 ;;
esac
export NO_PROXY=127.0.0.1,localhost
export no_proxy=$NO_PROXY
export HTTP_PROXY=http://127.0.0.1:1 HTTPS_PROXY=http://127.0.0.1:1 ALL_PROXY=http://127.0.0.1:1
export http_proxy=$HTTP_PROXY https_proxy=$HTTPS_PROXY all_proxy=$ALL_PROXY
echo "Hermes Agent  |  Qwen2.5-3B-Instruct  |  vulnerability-analysis"
echo
tail -1 "$arquivo" | fmt -w 90
echo
python laboratorio/mentoria.py "$arquivo"
