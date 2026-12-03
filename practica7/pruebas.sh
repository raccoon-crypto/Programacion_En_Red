#!/usr/bin/env bash
set -u
cd -- "$(dirname -- "$0")"
mkdir -p evidencias
set -o pipefail
run() { local name="$1"; shift; printf '\n=== %s ===\n' "$name"; "$@" 2>&1 | tee "evidencias/$name.txt"; local rc=${PIPESTATUS[0]}; printf 'Salida del comando: %s\n' "$rc"; }
run 01-get curl --max-time 30 --http1.1 -v https://httpbin.org/get
run 02-404 curl --max-time 30 --http1.1 -v https://httpbin.org/noexiste
run 03-500 curl --max-time 30 --http1.1 -v https://httpbin.org/status/500
run 04-post curl --max-time 30 --http1.1 -v -X POST -d 'apodo=ana' -H 'Content-Type: text/plain' https://httpbin.org/post
run 04-head curl --max-time 30 --http1.1 -v -I https://httpbin.org/get
run 05-netcat bash -c 'printf "GET /get HTTP/1.1\r\nHost: httpbin.org\r\n\r\n" | timeout 20 nc httpbin.org 80'
