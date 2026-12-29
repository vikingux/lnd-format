# Gramática EBNF única · LANDDY `.lnd` (perfil `lnd-1.2`)

Esta gramática resuelve de forma única las ambigüedades históricas entre `texto:` como propiedad frente al cuerpo libre, prefijos de bloque frente a tipos, y el versionado desacoplado (`perfil:` + `ext:`).

```ebnf
documento        = [ cabecera_firmada ] intro { seccion | item } EOF ;

cabecera_firmada = "// lnd_case:" valor_seg "·" { seg_cabecera "·" }
                   ( "hmac_sha256:" hex64 | "ed25519:" base64 ) EOL ;

intro            = { linea_comentario | linea_en_blanco | linea_intro } ;
linea_intro      = titulo_h1 | texto_libre ;
titulo_h1        = "# " { caracter_no_eol } EOL ;

linea_comentario = "//" EOL
                 | "// " { caracter_no_eol } EOL ;
seg_cabecera     = clave_cabecera sep_kv valor_seg ;
clave_cabecera   = "perfil" | "profile" | "规范版本"
                 | "ext" | "extensiones" | "extensions"
                 | "claves" | "keys" | "键名语言"
                 | "ámbito" | "ambito" | "scope" | "范围"
                 | "vistas sugeridas" | "suggested_views" | "建议视图"
                 | "id" | "tema" | "idioma" | "relacionado" | "versión" | "traducción"
                 | "lnd_case" | "commit" | "hmac_sha256" | "ed25519" ;

seccion          = "---" [ espacios ] EOL { linea_comentario | item } ;

item             = bloque | md_suelto ;

bloque           = apertura propiedades [ cuerpo ] cierre ;
apertura         = ("@" | "＠") tipo_bloque [ espacios_h identificador ] [ espacios_h ] EOL ;
tipo_bloque      = ident_ascii | ident_han ;
identificador    = { caracter_no_espacio }+ ;

propiedades      = { propiedad } ;
propiedad        = prop_simple | prop_multilinea ;
prop_simple      = clave_prop sep_kv [ " " | "\t" ] valor_linea EOL ;
prop_multilinea  = clave_prop ( "::" | "：：" ) [ espacios_h ] EOL
                   { linea_ml }
                   ( "::" | "：：" ) [ espacios_h ] EOL ;
clave_prop       = [a-z_] { [a-zA-Z0-9_-] } | ident_han ;
sep_kv           = ":" | "：" ;

cuerpo           = linea_en_blanco { linea_cuerpo } ;
linea_cuerpo     = linea_escapada | texto_no_cierre ;
linea_escapada   = "." { "." } ( "@" | "＠" | "---" | "::" | "//" ) { caracter_no_eol } EOL ;

cierre           = ( "@@" | "＠＠" ) [ espacios_h ] EOL ;
(* Nota: en modo --strict, cerrar un bloque por EOF, "---" u otra "@" emite LND-SYN-004 y sale con código 1. *)

md_suelto        = { linea_no_directiva }+ ;

(* Primitivas *)
hex64            = 64 * ( [0-9] | [a-f] | [A-F] ) ;
ident_ascii      = ( [A-Za-z_] ) { [A-Za-z0-9_-] } ;
ident_han        = { caracter_han }+ ;
espacios_h       = { " " | "\t" }+ ;
EOL              = "\n" ;  (* "\r\n" y "\r" se normalizan a "\n" antes del parseo *)
```

## Reglas de desambiguación (`texto:` vs. cuerpo libre)

1. **Inmediatamente después de `@tipo id`**: toda línea `clave: valor` (con `clave` empezando en minúscula, `_` o Han) pertenece a `propiedades`.
2. **Propiedad `texto:`**: es un atributo estructurado (p. ej. en `@afirmacion`, `@heading`, `@table`). Se diferencia inequívocamente del cuerpo libre porque aparece **antes** de la primera línea en blanco y cumple `prop_simple`.
3. **Primera línea en blanco** tras la apertura (o primera línea que no encaje en `propiedad`): cierra `propiedades` y abre `cuerpo` (Markdown libre). A partir de ese punto, `clave: valor` es prosa Markdown, **no** propiedad.
4. **Propiedades repetidas**: una clave declarada como `repetible: si` en el registro de atributos produce una lista ordenada; una clave no repetible emitida dos veces genera diagnóstico en modo estricto (`LND-ATTR-003`).
5. **Escapes**: un punto inicial antes de `@`, `＠`, `---`, `::` o `//` elimina exactamente un punto y desactiva la directiva.

## Versionado desacoplado (`perfil:` + `ext:`)

- `// perfil: lnd-1.1` sigue siendo 100 % válido (retrocompatibilidad total).
- `// perfil: lnd-1.2 · ext: paquidermus/v1, ontologia/v1, forense/v1` activa únicamente las validaciones aditivas de cada extensión declarada.
- Las extensiones válidas reconocidas por el perfil base son: `paquidermus/v1`, `ontologia/v1`, `forense/v1`, `seguridad/v1`, `skills/v1`.
- Extensiones desconocidas generan `info` (`LND-EXT-001`), nunca rompen el parseo ni la retrocompatibilidad.
