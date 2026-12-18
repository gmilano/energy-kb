#!/usr/bin/env bash
# CORRECCION DEL INSTRUMENTO, pase 58: raw.githubusercontent.com ES SENSIBLE A MAYUSCULAS.
# Toda sonda de licencia de los pases 42-57 uso SOLO mayusculas y por tanto su NO_GRANT no vale.
while IFS=$'\t' read -r repo br; do
  [ -z "$repo" ] && continue
  hit=""
  for p in LICENSE License license LICENSE.md License.md license.md LICENSE.txt license.txt \
           LICENCE Licence licence COPYING Copying copying NOTICE notice \
           DESCRIPTION pyproject.toml package.json Cargo.toml composer.json readme.md README.md Readme.md; do
    code=$(curl -s -o /tmp/p58r.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$br/$p")
    if [ "$code" = "200" ]; then
      b=$(wc -c < /tmp/p58r.$$ | tr -d ' ')
      g=$(grep -ioE 'MIT License|Apache License|BSD [0-9]-Clause|GNU (GENERAL|AFFERO|LESSER) PUBLIC|Mozilla Public|Unlicense|CC0' /tmp/p58r.$$ | head -1)
      d=$(sha256sum /tmp/p58r.$$ | cut -c1-12)
      [ -n "$g" ] && hit="$hit  ${p} (${b}B ${d}) -> ${g}\n"
      case "$p" in readme.md|README.md|Readme.md) [ -z "$g" ] && hit="$hit  ${p} (${b}B) -> presente, sin concesion\n";; esac
    fi
    rm -f /tmp/p58r.$$
  done
  [ -z "$hit" ] && hit="  NO_GRANT CONFIRMADO: ausente en 25 rutas (mayusculas, minusculas y mixtas) sobre la rama '$br'\n"
  printf '%s [%s]\n' "$repo" "$br"; printf "$hit"
done
