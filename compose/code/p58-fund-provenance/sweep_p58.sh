#!/usr/bin/env bash
# Barrido de medición del pase 58 — puerta nº 31 (procedencia del fondo).
# Orden OBLIGATORIO: (1) liveness por codigo de salida + NUMERO DE REFS,
# (2) default_branch por --symref ANTES del primer byte, (3) licencia por bytes.
ROWS="$1"
while read -r repo; do
  [ -z "$repo" ] && continue
  out=$(git ls-remote "https://github.com/$repo" 2>/dev/null); rc=$?
  refs=$(printf '%s' "$out" | grep -c . )
  if [ $rc -ne 0 ]; then printf '%s\tDEAD\trc=%s\trefs=0\t-\t-\t-\t-\n' "$repo" "$rc"; continue; fi
  br=$(git ls-remote --symref "https://github.com/$repo" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  [ -z "$br" ] && br="(VACIA)"
  found=""
  if [ "$br" != "(VACIA)" ]; then
    for p in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING DESCRIPTION pyproject.toml package.json Cargo.toml composer.json; do
      code=$(curl -s -o /tmp/p58lic.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$repo/$br/$p" 2>/dev/null)
      if [ "$code" = "200" ]; then
        b=$(wc -c < /tmp/p58lic.$$ | tr -d ' ')
        d=$(sha256sum /tmp/p58lic.$$ | cut -c1-12)
        # ¿concede? busca un identificador de licencia en el contenido
        g=$(grep -ioE 'MIT License|Apache License|BSD [0-9]-Clause|GNU (GENERAL|AFFERO|LESSER)|Mozilla Public|"license" *: *"[^"]+"|^License: .*|license *= *"[^"]+"' /tmp/p58lic.$$ | head -1 | tr -d '\n' | cut -c1-40)
        [ -z "$g" ] && g="SIN_CONCESION_EN_FICHERO"
        found="$found${p}|${b}B|${d}|${g};; "
      fi
      rm -f /tmp/p58lic.$$
    done
  fi
  [ -z "$found" ] && found="NO_GRANT: ausente en 10 rutas sobre la rama '$br'"
  printf '%s\tLIVE\trc=0\trefs=%s\t%s\t%s\n' "$repo" "$refs" "$br" "$found"
done < "$ROWS"
