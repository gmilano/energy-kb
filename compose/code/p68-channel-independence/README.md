# `p68-channel-independence` — la puerta de INDEPENDENCIA DE CANALES

**Pase 68 · puerta nº 41 · 2026-12-24**

## Qué corrige

La `Receta 259` del `pase 67` estableció: *«Afirma "no existe" sólo con `ABSENT`, es decir,
con cero en los dos canales»*. Esa regla **asume que `search/code` contiene a
`search/repositories`** — que si el nombre no lo encuentra, el contenido sí, y que por tanto
un cero en `code` cierra la pregunta.

**Este pase midió el contraejemplo:**

| Token | `search/repositories` | `search/code` |
|---|---|---|
| `desligamento_agente` | **1** (`fabianacrr/AgenteDesligamento`) | **0** |
| `intermediary_withdrawal` | **5** | **0** |

`code` devuelve **cero** sobre tokens que `repos` encuentra en repositorios **vivos**
(`git ls-remote` rc=0). `search/code` indexa sólo la rama por defecto, excluye por tamaño,
*forks* y popularidad, y no promete cobertura. ⇒ **Los dos canales no están anidados en
ninguna dirección: ninguno contiene al otro, y por tanto NINGÚN cero de NINGUNO de los dos
es prueba de ausencia por sí solo.**

## Qué expone

- `classify(repos, code)` → `UNMEASURED` · `UNAUDITABLE` · `ABSENT_BOTH` ·
  `RECOVERED_BY_CODE` · `RECOVERED_BY_NAME` · `PRESENT_BOTH`.
  **`RECOVERED_BY_NAME` es el estado que el `pase 67` no tenía.**
- `containment(filas)` → **las DOS afirmaciones de contención por separado**
  (`code_contains_repos`, `repos_contains_code`). Conflarlas fue el defecto que esta misma
  puerta atrapó en el texto del pase 68 **antes** de publicarlo.
- `absence_is_sound(repos, code)` → el único veredicto con el que esta KB puede escribir
  «no existe en abierto», y **aun ése es un suelo, no un censo**.
- `recovery_rate(filas)` → tasa de recuperación **auditable**: un token que vuelve con 19.840
  filas **no cuenta como recuperado**, porque volver ilegible no es volver (`67-L6`).

## Reglas que hace cumplir

1. **`None` no es cero.** Un `503 too many shards failed` del canal (le pasó a
   `agente representante CCEE`) es **no medido**, no ausente.
2. **Umbral de auditabilidad en 1.000 filas**, probado en sus dos fronteras (`1000` usable,
   `1001` inservible).
3. **Control negativo obligatorio.** El de este pase:
   `zqxjklmwvbnptfgh_notarealtoken_68` → `0`/`0`. **Es el único `ABSENT_BOTH` de la serie**,
   y el test lo afirma como aserto, no como comentario.

## Correr

```
cd compose/code/p68-channel-independence && python3 channel_independence_test.py
# OK — 27 asertos, puerta p68-channel-independence
```

## Medido en este pase

Tasa de recuperación auditable **3 de 7 = 42,9 %** (3 de 6 = 50 % sin contar el control),
frente al **72,7 %** del `pase 67`. ⇒ **La tasa es propia del plano, no una constante de la
flota** — que es exactamente lo que la nominación nº 2 del `pase 67` pedía medir.
