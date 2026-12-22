# Estudio de caso: perfiles independientes en una pelea local

## Contexto

En la aplicación privada, los personajes personalizados debían poder elegirse como contrincantes controlados por CPU, incluidos varios perfiles en una misma pelea. El reto consistía en que el resultado de la selección, el modelo visible y la voz en combate coincidieran, y que un perfil no sustituyera accidentalmente a otro. Las pruebas se hicieron sobre una copia experimental local, no sobre servicios en línea.

## Diseño: identidad por casilla, no por categoría

Una primera versión podía presentar correctamente los nombres y retratos mientras que el motor reutilizaba la instancia de otro luchador en la carga de combate. Esto provocó errores de apariencia e incluso un bloqueo. Se investigaron por separado el estado de la selección, la preparación de recursos, la lista de objetos y los datos de audio. El criterio que resolvió el defecto observado fue identificar cada combatiente mediante su casilla física y construir una instancia independiente para ella.

```mermaid
flowchart LR
    A[Selección por casilla] --> B[Resolución del perfil]
    B --> M[Recursos de modelo]
    B --> V[Selección de voz]
    M --> I[Instancia independiente]
    V --> I
    I --> O[Verificación de carga]
```

Un perfil repetido puede compartir una identidad lógica; eso no debería significar compartir el mismo objeto modificable. El archivo `fightprofile.py` demuestra precisamente esa diferencia en un entorno sintético. No emula el motor real ni reproduce su código interno.

## Diagnóstico de voz

Otro defecto fue que distintas selecciones de voz terminaban asociadas al mismo banco de sonido. En la investigación privada se separaron las voces lógicas y la selección efectiva de recursos de audio. En una prueba con la revisión experimental R35, se observó una pelea libre de cuatro luchadores con perfiles diferentes, y el probador confirmó voces diferenciadas. La correspondencia exacta entre todas las opciones auditivas y sus muestras no se certificó exhaustivamente.

## Accesorios y cambios persistentes

El proyecto privado también exploró la incorporación de accesorios decorativos al inventario, la composición de colores de una textura, la vista previa de un diseño y las incompatibilidades entre accesorios y vello facial. La persistencia de cambios exigía preservar datos de perfil, hacer respaldos y verificar las modificaciones antes de guardar. En esta publicación no se distribuyen geometrías, texturas, muestras, tarjetas de memoria ni conversores del videojuego.

## Validación y límites

| Alcance | Estado observado |
|---|---|
| Cuatro luchadores en pelea libre, modelos independientes | Verificado en la prueba local R34 |
| Voces diferenciadas de perfiles en pelea libre de cuatro | Confirmado por el probador en R35 |
| Selección correcta y definitiva en todos los demás modos | No validada exhaustivamente |
| Repetir un perfil en dos casillas sin efectos secundarios, en el motor real | No validado de forma exhaustiva |
| Demostrador público con datos sintéticos | Pruebas unitarias reproducibles incluidas |

La publicación no pretende sustituir una revisión de licencias o una auditoría completa del software privado. Su propósito es mostrar el proceso de investigación, la arquitectura de identidad por casilla y la manera de convertir errores encontrados durante una prueba en condiciones verificables.
