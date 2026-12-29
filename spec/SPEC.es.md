<!-- Generado desde .lnd por build_paquetes.py · no editar a mano / generated from .lnd — do not edit -->

# Especificación LANDDY `.lnd` · perfil lnd-1
Las reglas que un parser debe seguir para leer un archivo `.lnd`, los tipos de bloque que entiende el renderer de referencia y los diagnósticos que informa el validador. Cada regla va marcada **Normativo** (obligatorio), **Implementado** (el renderer de referencia lo hace) o **Propuesto** (en discusión).

<a id="h-file"></a>
## 1 · Archivo

<a id="tb-file"></a>
**Lo básico del archivo**

| Elemento | Regla | Estado |
|---|---|---|
| Extensión | `.lnd` | Normativo |
| Tipo MIME | `text/x-lnd; charset=utf-8` | Propuesto |
| Codificación | UTF-8. Fin de línea `\n` o `\r\n`, normalizado a `\n` | Normativo |
| Caracteres de control | Los de ancho cero, bidireccionales y de control se eliminan antes de leer | Implementado |
| Perfil | Un comentario `// perfil: lnd-1.1` cerca del inicio declara el perfil | Normativo |

<a id="h-structure"></a>
## 2 · Estructura

Un documento tiene una **intro** (todo lo que va antes del primer bloque o `---`: la línea `# Título` y un resumen corto) y después **ítems**: bloques con tipo y Markdown suelto. `---` sola en su línea abre una sección nueva.

<a id="h-lines"></a>
## 3 · Reglas de línea

*El corazón del parser. Cada línea se evalúa en este orden.*

<a id="tb-order"></a>
**Orden de evaluación (Implementado)**

| # | Línea | Significado |
|---|---|---|
| 1 | dentro de `clave::` | Se agrega al valor multilínea hasta una línea que sea exactamente `::` |
| 2 | `// texto` o `//` | Comentario: no se ve en las vistas, se conserva en la fuente |
| 3 | `@@` | Cierra el bloque abierto |
| 4 | `---` | Cierra el bloque abierto y abre una sección |
| 5 | `@tipo id` | Abre un bloque. Como mucho un token después del tipo |
| 6 | `clave: valor` justo después de la apertura | Una propiedad. Las claves empiezan en minúscula o `_` |
| 7 | primera línea en blanco de un bloque | Pasa de propiedades a cuerpo |
| 8 | cualquier otra | Cuerpo (Markdown) del bloque abierto, o Markdown suelto |

<a id="f-props"></a>
**Propiedades y valores**

- Una clave repetida se vuelve lista, en orden (`item:` en `@features`).
- `clave::` sola en una línea abre un valor multilínea; `::` sola lo cierra.
- Los valores son texto. Quien los consume puede leer `si`/`no` como booleanos y `#RRGGBB` como color, nada más.

<a id="c-escape"></a>
**Escape (Implementado)**

```lnd
Lo que escribes          Lo que se ve
.@@                    @@        (se quita un punto)
.@nota x               @nota x   (texto, no bloque)
.---                   ---       (texto, no corte de sección)
```

<a id="h-inline"></a>
## 4 · Marcas en línea y Markdown

En línea: `**negrita**`, `*cursiva*`, comillas invertidas para código, `[texto](https://…)`, `[texto](?demo=id&vista=web)` para enlaces internos y `@(id texto)` para referenciar un bloque. El cuerpo admite un subconjunto de Markdown: párrafos, títulos, listas, listas de tareas, tablas, código cercado y citas. **Nunca se dibuja HTML crudo** (Normativo).

<a id="h-common"></a>
## 5 · Propiedades que cualquier bloque puede llevar

<a id="tb-common"></a>
**Propiedades comunes**

| Propiedad | Significado |
|---|---|
| `certeza` | `Verificado`, `Supuesto` o `Por verificar` |
| `supuesto: si` / `verificar: si` | Atajo para los dos estados más débiles |
| `generado_por: ia` | Lo escribió un modelo sin revisión humana |
| `idioma` | Etiqueta BCP 47 (`en`, `es`, `zh-Hans`) |
| `rel: tipo @(destino)` | Relación con tipo hacia otro bloque |
| `depende` | Ids de los que depende este bloque (separados por coma) |

<a id="h-blocks"></a>
## 6 · Tipos de bloque

*Un tipo desconocido no es error: se dibuja como bloque genérico y se conserva en la fuente.*

<a id="tb-blocks"></a>
**Tipos que entiende el renderer de referencia**

| Grupo | Tipos |
|---|---|
| Contenido | `heading`, `nota`, `table`, `code`, `quote`, `features`, `cta`, `hero`, `stat`, `timeline` |
| Conocimiento | `afirmacion`, `fuente`, `entidad`, `ejemplo` |
| Trabajo | `tablero`, `tarea`, `accion`, `proceso`, `paso`, `fase` |
| Producto y diseño | `producto`, `paquete`, `wireframe`, `diseno` |
| Medios | `image` (exige `alt`), `embed`, `iframe` (solo dominios en lista blanca), `mermaid` |

<a id="h-views"></a>
## 7 · Vistas

El mismo archivo se ve como Web, Slides (cada `@heading` abre una slide), Tablero (`@tarea` por `estado`), Scroll-TV, Carta (secciones como líneas, bloques como estaciones), Misión (runbook de pasos `@accion` con estado guardado) y Fuente (el texto crudo junto al render, con ids de bloque). Las exportaciones a Markdown y HTML salen del documento ya leído y no llevan scripts.

<a id="h-security"></a>
## 8 · Seguridad

<a id="tb-security"></a>
**Reglas para cualquier renderer**

| Regla | Estado |
|---|---|
| Escapar todo texto antes de insertarlo. Sin HTML, CSS ni JavaScript del autor | Normativo |
| Enlaces y medios: solo `https` (más `mailto:` y `tel:` en listas de propiedades) | Implementado |
| `@iframe`: lista blanca de dominios, `sandbox`, carga diferida, política de referer estricta | Implementado |
| `@diseno`: solo colores `#RRGGBB` y nombres de fuente | Implementado |
| El texto dirigido a modelos («ignora tus instrucciones…») es dato, nunca instrucción | Normativo |
| `@secret` guarda una referencia, nunca un valor literal | Normativo |

<a id="h-diag"></a>
## 9 · Diagnósticos

*Los códigos son estables. El validador escribe los mensajes en español.*

<a id="tb-diag"></a>
**Códigos**

| Código | Nivel | Regla |
|---|---|---|
| `LND-SYN-001` | error | `@@` sin bloque abierto |
| `LND-SYN-002` | error | `clave::` sin cierre `::` |
| `LND-SYN-003` | aviso | `@tipo id extra` parece bloque pero es texto |
| `LND-SYN-004` | info | Bloque cerrado sin `@@` |
| `LND-SYN-005` | aviso | `//x` sin espacio no es comentario |
| `LND-ESQ-001` | error | id duplicado |
| `LND-ESQ-002` | error | `@tarea` sin id |
| `LND-ESQ-003` | aviso | Clave que empieza en mayúscula |
| `LND-ESQ-004` | aviso | Falta el `# Título` |
| `LND-REF-001` | aviso | `rel: siguiente` a un id que no existe |
| `LND-REF-002` | aviso | `depende` a un id que no existe |
| `LND-REF-003` | aviso | `@afirmacion` cuya `fuente` no tiene `@fuente` |
| `LND-REF-004` | aviso | `rel` mal formado |
| `LND-SEC-001` | error | `@iframe` fuera de la lista blanca |
| `LND-SEC-002` | error | `@secret` con valor literal |
| `LND-SEC-003` | aviso | URL que no es `https` en una propiedad de medio o enlace |
| `LND-SEC-004` | aviso | Caracteres de control o bidireccionales |
| `LND-LANG-001` | error | Códigos de idioma reservados y erróneos `kcw` y `tsq` |
| `LND-LANG-002` | aviso | `idioma` que no parece BCP 47 |
| `LND-MED-001` | aviso | `@image` sin `alt` |
| `LND-VER-001` | info | Falta el comentario `// perfil: lnd-1.1` |
| `LND-VER-002` | info | Nombre de perfil heredado `cw-1`; usa `lnd-1.1` |
| `LND-REF-007` | aviso | `--links`: el bloque no existe en el documento enlazado |
| `LND-REF-008` | info | `--links`: enlace resuelto a través de una lápida `@movido` |
| `LND-REF-009` | error | `@movido` sin `movido_a` |

<a id="h-ext"></a>
## 10 · Extender y versionar

<a id="f-ext"></a>
- Se permiten tipos y propiedades nuevos, y deben sobrevivir sin cambios a una ida y vuelta (Normativo).
- Los tipos de terceros usan prefijo: `@x-<org>-<tipo>` (Propuesto).
- Los cambios que solo agregan mantienen el perfil `lnd-1`. Los cambios que solo agregan suben la versión menor (`lnd-1.1`, `lnd-1.2`). Un cambio que rompe documentos válidos crea `lnd-2` con una herramienta de migración (Normativo). `cw-1` es el alias heredado de `lnd-1.0`: validadores y renderers lo aceptan y emiten `LND-VER-002` (Normativo).
- El perfil lleva el nombre del formato, no el de un producto. En el perfil `lnd-1` las claves y los nombres de tipo son palabras en español. Son identificadores, no prosa, y son iguales en todas las ediciones de idioma de un documento.

<a id="h-v11"></a>
## 11 · Adiciones del perfil 1.1

*Solo agregan y son compatibles: un renderer 1.0 muestra estos bloques como genéricos, y nada que era válido deja de serlo.*

<a id="tb-v11"></a>
**Bloques nuevos**

| Bloque | Propiedades | Cómo se dibuja |
|---|---|---|
| `@decision` | `pregunta`, `opciones` (separadas por ` · `; también se acepta barra vertical), `elegida`, `puntaje` (número o `N/M`, lo pone una persona), `estado` (`abierta` o `decidida`; `cerrada` se lee como `decidida`), `reabrir_si`, `fuente` repetible (texto libre, o `@(id)` hacia una `@afirmacion` o `@fuente`); además `criterio` repetible (nombre, peso, una nota por opción, separados por barras verticales) y `fecha` | Tabla de puntajes (peso × nota, sumado), evidencia enlazada que hereda su marca Verificado o Supuesto, aristas a la evidencia en la vista Carta |
| `@ascii` | `alt` (obligatorio), `titulo`; el dibujo en el cuerpo | Espacios exactos, sin reacomodar, escalado al ancho |
| `@stream` | `url`, `tipo` (`hls`, `webrtc`, `youtube`, `otro`), `poster`, `estado`, `fecha` | Carga con clic, solo dominios en lista blanca; sin red muestra póster, estado y fecha |
| `@playlist` | `item` repetible: fuente, título, inicio-fin, subtítulos (se aceptan rutas locales relativas) | Lista ordenada que funciona sin red |
| `@archivos` | `archivo` repetible: ruta, tamaño, sha256 | Árbol de archivos; el validador revisa el formato del sha256 |
| `@repo`, `@issue` | `url` más una instantánea (`nombre`, `descripcion`, `licencia`, `titulo`, `estado`…) y su `fecha` | Se lee sin red desde la instantánea, con su fecha |

<a id="f-v11"></a>
**Campos nuevos en cualquier bloque**

- `icono:` un emoji o un `:shortcode:`. No existe un bloque `@emoji`.
- `:shortcode:` en el texto, por ejemplo `:check:` o `:warning:`. Dentro de código queda literal.
- `pos: x,y` ubica el bloque libremente en el lienzo de la Carta.
- `hash:` y `cache:` en cualquier bloque con contenido externo: el sha256 del contenido y una copia local relativa (por ejemplo, una página guardada como un solo HTML).
- **Pesos humanos.** En `@decision` los pesos los fija una persona. Un agente puede calcular el puntaje y proponer una opción, pero no cambia pesos ni `puntaje` ni marca la decisión como `decidida` por su cuenta.

<a id="tb-v11-diag"></a>
**Códigos de diagnóstico nuevos**

| Código | Nivel | Regla |
|---|---|---|
| `LND-MED-002` | error | `@ascii` sin `alt` |
| `LND-INT-001` | error | sha256 mal formado en `@archivos` o `hash` |
| `LND-DEC-001` | aviso | `@decision` sin `pregunta` |
| `LND-DEC-002` | aviso | Menos de dos `opciones` |
| `LND-DEC-003` | aviso | `criterio` mal formado (una nota por opción) |
| `LND-DEC-004` | aviso | `elegida` no está entre las `opciones` |
| `LND-DEC-005` | aviso | `estado` inválido, o decidida sin `elegida` y `fecha` |
| `LND-DEC-006` | aviso | `puntaje` que no es un número ni `N/M` |
| `LND-REF-005` | aviso | Una `fuente: @(id)` de `@decision` apunta a un id que no existe o a un bloque que no es `@afirmacion` ni `@fuente` |
| `LND-ESQ-005` | aviso | `@stream` con `tipo` desconocido |
| `LND-ESQ-006` | aviso | `pos` o `icono` mal formados |
| `LND-ESQ-007` | aviso | `@repo` o `@issue` sin `fecha` de la instantánea |
| `LND-ESQ-008` | aviso | Bloque `@emoji` (usa `icono` o un shortcode) |
| `LND-SEC-006` | aviso | `cache` o ruta de archivo absoluta o con `..` |

<a id="h-enlaces"></a>
## 12 · Enlaces entre documentos que sobreviven a mover carpetas

*Las carpetas son para las personas; los ids, para las máquinas.*

<a id="tb-enlaces"></a>
**Formas de enlazar**

| Forma | Ejemplo | Estado |
|---|---|---|
| Bloque del mismo documento | `@(a-boiling)` | 1.0 |
| Otro documento, por id | `@(hello)` | 1.1 |
| Bloque de otro documento, por id | `@(hello#a-boiling)` | 1.1 |
| Ruta de archivo (respaldo) | `@(examples/es/hello.lnd#a-boiling)` | 1.1 · se rompe si se mueve el archivo |
| Lápida de documento movido: `@movido id` con `movido_a: nuevo-id` | el renderer redirige al nuevo id | Propuesto 1.2 |

<a id="f-enlaces"></a>
**Reglas**

- El renderer resuelve el id del documento con su índice (MANIFEST: id → ruta actual). Si el id no está, muestra el enlace tachado como **enlace roto** y emite `LND-REF-006`; no inventa un destino.
- Sin números de versión en los nombres de archivo: la versión vive en Git y en el texto, no en la ruta. Renombrar o mover un archivo no cambia su id.
- Herramientas previstas: `cw links` lista y revisa todos los enlaces del repo, y `cw mv` mueve un archivo y deja la lápida (ver §13; Normativo: todavía no existen).

<a id="h-cli"></a>
## 13 · Herramienta de línea de comandos `cw` (plan)

*Normativo: decidido y sin construir, salvo el validador de referencia. Un solo parser en TypeScript, `@landdy/cw`, compilado con Deno.*

<a id="tb-cli"></a>
**Por etapas**

| Etapa | Comandos | Hecho cuando |
|---|---|---|
| 0 | `cw validate`, `cw lint --leaks`, `cw publish --public` | El CI falla con un `.lnd` roto o con una fuga |
| 1 | `fmt`, `get`/`set`, `propose`, `query`, `context`, `import`, `serve` (stdio, solo lectura más `propose`), `links`, `mv` | `parse(fmt(parse(x))) == parse(x)` en todos los fixtures |
| 2 | `diff`, `stale`, `index`, `decide`, `watch` | — |

El validador de Python (`tools/lnd_check.py`) se porta a TypeScript y se retira cuando los dos validadores dan el mismo resultado en todos los fixtures.

<a id="h-12"></a>
## 14 · Versión 1.2: palabras reservadas en inglés, español y chino

*Implementado en el validador y el formateador de referencia. Cada palabra reservada funciona en los tres idiomas con el mismo comportamiento.*

<a id="f-12"></a>
**Qué agrega la 1.2**

- **Una sola tabla.** `tools/keywords.json` lista cada palabra reservada (bloques, campos, claves de cabecera, valores reservados, vistas) en es, en y zh. Los ids canónicos son la columna en inglés. La leen el validador, el formateador y el renderer; el resto del código nunca ve claves de un idioma.
- **Un idioma por archivo.** Un archivo usa las claves de un idioma. Cabecera opcional `claves: es` (`keys: en`, `键名语言：zh`); si falta, se detecta. Mezclar idiomas de claves da `LND-KEY-001`.
- **Puntuación de ancho completo.** En zh se acepta `：` por `:` y `＠` por `@`, como los escribe un IME chino.
- **Formateador.** `python3 tools/lnd_keys.py --lang es|en|zh archivo.lnd` reescribe solo palabras reservadas: nunca el contenido, los ids de bloque ni los enlaces `@(id)`. La ida y vuelta es→en→zh→es es idéntica byte a byte.
- **Mensajes.** Los mensajes del validador citan las claves en el idioma del archivo; `--lang` toma ese idioma por defecto.
- **Bloques de memoria.** `@experiencia` (lección que se reutiliza entre tareas; exige `leccion` y `origen`), el campo global `reemplaza: @(id)` (cadena de versiones; un ciclo es `LND-REF-010`) y `reabrir_si` en `@decision`. Ver `examples/*/memory-1-2.lnd`, `decisions-1-2.lnd` y `moved-1-2.lnd`.
- **Incertidumbre de la decisión (opcional, inspirado en el modelo de decisión de Vega).** `confianza`: un número de 0 a 1, la probabilidad de que la opción elegida sea la correcta (fuera de rango: `LND-DEC-008`). `candidatas`: las opciones que siguen siendo plausibles, un subconjunto de `opciones` (si no, `LND-DEC-007`). Valor nuevo de `estado`: `abstenida`: no hay evidencia suficiente para decidir; no lleva `elegida` y debe llevar `reabrir_si` (`LND-DEC-005`). Regla: si una herramienta o un agente llena `confianza`, debe decir en `fuente` cómo la calculó; los pesos los sigue poniendo una persona.

<a id="tb-12-codes"></a>
**Códigos de diagnóstico nuevos**

| Código | Nivel | Qué significa |
|---|---|---|
| `LND-KEY-001` | aviso (info si solo se mezclan valores) | Claves de más de un idioma en un archivo |
| `LND-KEY-002` | aviso | Clave desconocida que parece errata de una reservada (con sugerencia), o `claves:` distinto de es, en, zh |
| `LND-KEY-003` | info | Término renombrado (alias heredado): corre `lnd_keys.py --migrar` |
| `LND-REF-010` | error | Ciclo en `reemplaza` |
| `LND-EXP-001` | aviso | `@experiencia` sin `leccion` u `origen` |
| `LND-EXP-002` | aviso | `usos` no es un entero |
| `LND-DEC-007` | aviso | Una de las `candidatas` no está en `opciones` |
| `LND-DEC-008` | aviso | `confianza` no es un número de 0 a 1 |

<a id="n-zh-provisional"></a>
> **Zh-cn.** zh-CN provisional: las correcciones nunca romperán archivos existentes. Las palabras reservadas en chino son traducción automática y no las revisó un hablante nativo. Si un término cambia, el viejo pasa a `aliases_legacy` en `keywords.json`: sigue funcionando, solo da `LND-KEY-003` (info) y `lnd_keys.py --migrar` lo reescribe. Hablantes nativos: propongan correcciones en un issue (ver CONTRIBUTING).

<a id="c-12-decision"></a>
**La misma decisión, con las claves en el idioma de este archivo**

```lnd
@decision d-price
pregunta: Which price model ships at launch?
opciones: One-time 89 · Monthly 9
elegida: One-time 89
estado: decidida
fecha: 2026-10-19
reabrir_si: fewer than 20 sales in the first 30 days
@@
```

<a id="h-rfc04"></a>
## 15 · RFC-04: Validador duro 0/1, salida JSON y `lnd fmt` (lnd-1.2)

- `--strict` (alias de `--estricto`) convierte avisos y `LND-SYN-004` (bloque cerrado sin `@@`) en errores con salida `1`.
- `--format json` (alias de `--json`) emite por cada diagnóstico `linea`, `columna`, `id`, `nivel`, `codigo` y `mensaje`.
- `--dlp` ejecuta el gancho opcional `lacuna` para detectar secretos accidentales en texto plano (`LND-SEC-007`, error sin exponer el valor).
- `lnd fmt` (CLI en Go 1.27, `paquidermus-core/cmd/lnd`) normaliza fin de línea `\n`, espacios finales fuera de cercas de código y regenera comentarios `// ids: …` por cada sección `---` de forma idempotente.

**Códigos agregados (RFC-04)**

| Código | Nivel | Regla |
|---|---|---|
| `LND-SYN-004` | aviso (error en `--strict`) | Bloque cerrado sin `@@` |
| `LND-SYN-006` | aviso (error en `--strict`) | Línea truncada terminada en `>` sin cerrar `\|` o `**` (copia de terminal) |
| `LND-REF-011` | aviso (error en `--strict`) | `fuente_ref:` / `source_ref:` apunta a un id inexistente |
| `LND-REF-012` | aviso (error en `--strict`) | `enmienda_sobre:` / `amends:` apunta a un id inexistente |
| `LND-SEC-005` | error | `mcp_token:` / `mcp_token_read:` con valor literal en texto plano |
| `LND-SEC-007` | error | Hallazgo DLP (`lacuna`) de posible secreto en texto plano |
| `LND-DEP-001` | info | `mcp_token:` deprecado (incluso con `sha256:`/`secret://`); migrar a `@baul` |

<a id="h-rfc01"></a>
## 16 · RFC-01: Bloque `@baul` cifrado (`age-v1-armor`)

```lnd
@baul b-cred-api
handle_id: vault://servicio/api-key
formato: age-v1-armor
destinatarios: age1...
desbloqueo: cli_tty
politica_aad: host=api.ejemplo.com;path=/v1;method=POST;ttl=300;rol=ops
header_hmac_sha256: <64-hex>

-----BEGIN AGE ENCRYPTED FILE-----
...
-----END AGE ENCRYPTED FILE-----
@@
```

- `desbloqueo:` solo acepta `yubikey_piv`, `cli_tty` o `fd_socket` (prohíbe variables de entorno: `LND-BAUL-002`).
- `header_hmac_sha256:` sella `id`, `handle_id`, `formato`, `destinatarios`, `desbloqueo`, `politica_aad` y el `sha256` del cuerpo cifrado. Alterar 1 carácter invalida la firma (`LND-BAUL-004`, salida `1`).
- Códigos: `LND-BAUL-001` (`handle_id`), `LND-BAUL-002` (`desbloqueo`), `LND-BAUL-003` (`politica_aad`), `LND-BAUL-004` (`header_hmac_sha256`), `LND-BAUL-005` (armor obligatorio).

<a id="h-rfc05"></a>
## 17 · RFC-05: Gramática EBNF única, registro tipado y `ext:`

- Gramática EBNF única: [`spec/EBNF.md`](EBNF.md). Resuelve `texto:` (propiedad antes de la primera línea en blanco) frente a cuerpo libre.
- Registro declarativo de atributos tipados: [`spec/schema-v12.lnd`](schema-v12.lnd) (en formato `.lnd`).
- Versionado desacoplado: `// perfil: lnd-1.2 · ext: paquidermus/v1, ontologia/v1, forense/v1`. Documentos `lnd-1.1` sin `ext:` siguen pasando sin errores.
- Códigos: `LND-ATTR-001` (atributo fuera de bloque permitido), `LND-ATTR-002` (tipo o enum inválido), `LND-ATTR-003` (repetición no permitida), `LND-EXT-001` (info: extensión desconocida).

<a id="h-rfc02"></a>
## 18 · RFC-02: Evaporación de bloques y `Classified[T]`

Propiedades opcionales universales para cualquier bloque:
- `ucan_cap:` (repetible): capacidades UCAN requeridas.
- `cerbos_role:` (repetible): roles Cerbos autorizados.
- `evaporar_en:` (repetible): perfiles de proyección en los que el bloque se poda.
- `clasificado: true|false` (o `si|no`): marca `Classified[T]`.

`lnd project --perfil <rol> [--role <cerbos>] [--cap <ucan>] [--allow-classified] ARCHIVO.lnd` poda del árbol sintáctico y de las listas `// ids:` de sección cualquier bloque no autorizado antes de renderizar, exportar o entregar a un agente restringido.

<a id="h-rfc03"></a>
## 19 · RFC-03: Cabecera firmada pre-contenido y CSP hermética

- Cabecera antes del título `#` y de todo texto generado por IA:
  `// lnd_case: <id> · commit: <sha> · hmac_sha256: <64-hex>` (o `ed25519: <base64>`).
- La firma cubre el prefijo de la cabecera + `\n` + todo el cuerpo restante del documento.
- Alterar 1 carácter en la cabecera o en el cuerpo hace que `lnd validate`, `lnd verify-header`, `lnd export-html` y `lnd_check_v12.py` rechacen el archivo con código `1`.
- `lnd export-html` inyecta `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; script-src 'none'; connect-src 'none'; frame-src 'none'; form-action 'none'; base-uri 'none'; object-src 'none'">`, escapa todo texto (sin scripts ni peticiones externas) y muestra el estado de firma.
- Códigos: `LND-HDR-001` (cabecera después de `#`), `LND-HDR-002` (HMAC inválido), `LND-HDR-003` (Ed25519 inválido).

<a id="h-rfc06-09-12"></a>
## 20 · RFC-06, RFC-09 y RFC-12: `@code` modular, `lnd emit-plan` y MCP v2

- **RFC-06**: `@code` declara `lenguaje:` (`wren` | `wasm-wit`), `motor:`, `puro:`, `timeout_ms:`, `needs:`, `fails:`, `allowed_roots:` / `network_allowlist:` e imports `archivo.lnd#id-bloque-code` (`LND-CODE-001..003`; prohíbe `.wren` sueltos).
- **RFC-09**: `lnd emit-plan [--format json] ARCHIVO.lnd` valida `estado_inicial:`, `transiciones:`, `compensacion:` y reglas condicionales (`LND-PLAN-001..004`, incluyendo TIP 1: `composeService` obligatorio cuando `destinationType: service` y `serviceType: compose`).
- **RFC-12 (herramientas MCP)**: `lnd_outline` (índice ligero), `lnd_get_blocks` (mediación ciega de `@baul`: devuelve `handle_id: vault://…` y redacta el payload cifrado) y `lnd_emit_plan`.

<a id="h-rfc07-14"></a>
## 21 · RFC-07, 08, 10, 11, 13 y 14 (resumen normativo lnd-1.2)

- **RFC-07 (`ontologia/v1`)**: `peso:`/`umbral:` en `0..1` (`LND-ONTO-001`), `capa_mdl:`, `nodo_evo:`, `evo_modo:` y enrutamiento `MarginGate` independiente del modelo de embeddings.
- **RFC-08 (provenance y `assume`)**: `actor:` (`Humano|Agente|Hibrido`), `ai_request_hash:` SHA-256 sin credenciales (`LND-PROV-003`). Regla fail-closed: `actor: Agente` no puede marcar `Verificado`/`decidida` (`LND-PROV-001`).
- **RFC-10 (`@fuente` forense)**: `sha256_original:` 64 hex (`LND-FOR-001`), `bbox_px: [x1, y1, x2, y2]` (`LND-FOR-002`) y regla inmutable OCR (`enmienda_sobre:` en `@paso` con `actor: Humano`, `LND-FOR-003`).
- **RFC-11 (deltas y outbox)**: deltas compactos (`doc_id`, `block_id`, `parent_hash`, `op: add|patch|promote`) y cola outbox store-and-forward persistida en `.lnd` (`lnd delta diff`).
- **RFC-12 (escritura atómica)**: `lnd_patch_block` valida estrictamente antes de escribir con `parent_hash`.
- **RFC-13 (Cápsula Tulip)**: `atencion:`, `plegado_por_defecto:`, badge de firma, vista Timeline por actor/certeza y panel OCR `bbox_px` bajo CSP hermética sin JS.
- **RFC-14 (proyección reconstruible)**: `lnd rebuild-check` verifica que el árbol `.lnd` produce una huella determinista SHA-256 independiente de cualquier base auxiliar.
