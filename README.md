# Lo que se esconde detrás de las estafas digitales en Bolivia

Datos y cálculos del especial de [Con Chuwis](https://conchuwis.com) sobre las apps trampa que se anuncian en Bolivia, publicado en diciembre de 2026.

Abrimos dos apps. La primera es **Ratito**, que una víctima nos señaló y de la que nos pasó el enlace. La segunda es una falsa **Xuper TV**, que se anunciaba en Facebook. Grabamos su instalación en un teléfono simulado y leímos su código. Son programas distintos y no está probado que sean del mismo grupo.

Aquí están las tablas que salieron de ese trabajo, 25 capturas con su huella digital, los anuncios y las páginas que reparten estas apps, los relatos publicados en Bolivia y las medidas que tomaron otros países. Cómo se hizo cada cosa está en [`METODO.md`](METODO.md).

## Antes de usar

- **Las direcciones están desactivadas** (`sitio[.]com`, `hxxps`). Son peligrosas. No las visites. Lo que sigue a la barra va tapado con un número, porque puede llevar a la app. El mismo número es el mismo enlace.
- **Las apps no se comparten.** `datos/muestras_apk.csv` trae sus huellas SHA-256, para reconocerlas.
- **No hay nombres de víctimas** ni de las personas que recibieron el dinero.
- **Leer un código no es ver un robo.** Las tablas dicen qué se vio (`visto`), qué está en el código (`leido`) y qué no se encontró (`no_hallado`).
- No está probado que una de estas dos apps haya vaciado una cuenta en particular. Haría falta la pericia de un celular.

## Qué hay

- [`datos/`](datos): las tablas.
- [`evidencias/`](evidencias): las capturas y su registro, [`evidencias.csv`](evidencias/evidencias.csv), que dice qué prueba cada una y qué no.
- [`analisis/`](analisis) y [`pruebas/`](pruebas): los cálculos y las comprobaciones.

| Tabla | Qué es | Filas |
|---|---|---|
| [`ratito_permisos.csv`](datos/ratito_permisos.csv) | Permisos que pide el segundo programa de Ratito, en palabras comunes | 50 |
| [`ratito_funciones.csv`](datos/ratito_funciones.csv) | Funciones de Ratito que se pueden usar a distancia | 66 |
| [`ratito_pantallas.csv`](datos/ratito_pantallas.csv) | Pantallas falsas de Ratito, con su texto | 16 |
| [`ratito_relato_y_codigo.csv`](datos/ratito_relato_y_codigo.csv) | Lo que contaron las víctimas frente a lo que hay en el código de Ratito | 19 |
| [`centrales.csv`](datos/centrales.csv) | Servidores desde donde se manejan los programas, según registros públicos | 4 |
| [`muestras_apk.csv`](datos/muestras_apk.csv) | Huellas digitales de las apps analizadas | 8 |
| [`dominios.csv`](datos/dominios.csv) | Direcciones de las páginas trampa, con su fecha de registro | 64 |
| [`anuncios.csv`](datos/anuncios.csv) | Anuncios activos en Bolivia con el nombre Xuper TV, uno por fila (16-dic-2026, 12:28) | 72 |
| [`anuncios_manana.csv`](datos/anuncios_manana.csv) | Conteo por página de la mañana del mismo día | 6 |
| [`xuper_permisos.csv`](datos/xuper_permisos.csv) | Permisos que pide la falsa Xuper TV | 59 |
| [`xuper_ordenes.csv`](datos/xuper_ordenes.csv) | Órdenes que la falsa Xuper TV entiende a distancia | 56 |
| [`xuper_pantallas.csv`](datos/xuper_pantallas.csv) | Pantallas falsas de Xuper TV, con su texto y traducción | 29 |
| [`xuper_apps_vigiladas.csv`](datos/xuper_apps_vigiladas.csv) | Apps que nombra el código de Xuper TV | 23 |
| [`xuper_pistas.csv`](datos/xuper_pistas.csv) | Pistas sobre quién hizo la falsa Xuper TV, con su otra explicación posible | 19 |
| [`xuper_relato_y_codigo.csv`](datos/xuper_relato_y_codigo.csv) | Lo que contaron las víctimas frente al código de Xuper TV | 18 |
| [`casos_ola.csv`](datos/casos_ola.csv) | Relatos de cuentas vaciadas publicados en Bolivia, sin nombres | 28 |
| [`casos_ola_ruta.csv`](datos/casos_ola_ruta.csv) | Transferencias y destinos de los mismos relatos | 28 |
| [`cronologia.csv`](datos/cronologia.csv) | Hechos de la ola en Bolivia | 26 |
| [`ia_evidencias.csv`](datos/ia_evidencias.csv) | Evidencia a favor y en contra de que la inteligencia artificial facilite estas apps | 30 |
| [`linea_kits.csv`](datos/linea_kits.csv) | Programas parecidos desde 2022 | 13 |
| [`incidentes_mundiales.csv`](datos/incidentes_mundiales.csv) | Grandes robos digitales, para comparar | 11 |
| [`terreno.csv`](datos/terreno.csv) | Indicadores de Bolivia y la región | 32 |
| [`medidas.csv`](datos/medidas.csv) | Ocho medidas, con su evidencia y lo que dejan pasar | 8 |
| [`normas.csv`](datos/normas.csv) | Normas bolivianas aplicables, con su texto | 33 |

El significado de cada columna está en [`datos/diccionario.csv`](datos/diccionario.csv). El nivel de una fuente es A (documento o dato primario, o evidencia propia), B (prensa o empresa que cita) o C (indicio).

## Rehacer los cálculos

Solo hace falta Python 3.10 o superior, sin instalar nada.

```bash
python3 analisis/cifras.py      # recalcula las cifras del especial y las compara con las publicadas
python3 pruebas/comprobar.py    # revisa tablas, direcciones desactivadas y diccionario
```

## Límites

- Los anuncios son los que mostró la Biblioteca de anuncios de Meta el 16 de diciembre de 2026 en nuestras búsquedas. No son el total.
- El conteo de la mañana (`anuncios_manana.csv`) es por página. No se guardó una fila por anuncio y usó otra búsqueda, así que no se puede comparar con el del mediodía.
- Las direcciones de la familia de Ratito comparten página, servidores o patrón. No está probado que sean de un mismo grupo, ni del mismo que Xuper TV.
- Los relatos son los que publicó la prensa. No son una muestra de las víctimas, y la suma de los montos es un piso.

## Licencia

Datos y textos, [CC BY 4.0](LICENSE-datos.md). Código, [MIT](LICENSE). Las capturas de apps y páginas pertenecen a sus autores y se reproducen como evidencia. Si encuentras un error, abre un *issue*.
