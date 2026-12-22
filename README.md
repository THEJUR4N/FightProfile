# FightProfile

Estudio de caso y demostrador independiente de un proyecto personal de gestión de perfiles y diagnóstico de luchadores en partidas locales.

> El proyecto privado surgió al experimentar con *Def Jam: Fight for NY* en un emulador. Este repositorio **no contiene el juego, el parche jugable, el programa privado completo, recursos extraídos ni herramientas que modifiquen la memoria del emulador**. Contiene una explicación técnica de lo aprendido y un demostrador autónomo con datos sintéticos. No pertenece ni está afiliado a los titulares de las marcas mencionadas.

## Objetivo del proyecto privado

Desarrollar una herramienta de escritorio que permitiera seleccionar personajes personalizados de la CPU por casilla, observar la correspondencia entre nombre y apariencia, asignar voces y personalizar accesorios. La experimentación fue local, con copias de prueba independientes del juego principal.

## Qué incluye esta publicación

- Un modelo de datos para separar casillas físicas, perfiles, recursos gráficos, voces e instancias de luchadores.
- Una simulación reproducible de dos a cuatro puestos; la interfaz gráfica ilustra cuatro.
- Un verificador que detecta casillas faltantes, duplicación de instancias o discrepancias de perfil, modelo y voz.
- Pruebas unitarias de estas reglas y una interfaz de demostración opcional sin conexión a ningún juego.
- [Estudio de caso técnico](CASO-DE-ESTUDIO.md) con alcance y limitaciones del proyecto original.

El programa publicado no requiere emulador, ROM, memoria de juego, voces, modelos 3D ni recursos externos. Utiliza exclusivamente la biblioteca estándar de Python.

## Ejecutar

Python 3.10 o posterior. Desde la raíz del repositorio:

```bash
python fightprofile.py
python fightprofile.py --gui
python -m unittest discover -s tests -v
```

Para simular automáticamente un defecto y comprobar su detección:

```bash
python fightprofile.py --defect
```

Esta última orden devuelve un código de salida distinto de cero de forma intencionada, y enumera los errores detectados.

## Autoría y transparencia

Proyecto personal dirigido por **JUR4N**: identificación de problemas, requisitos, dirección funcional, seguimiento y validación mediante pruebas interactivas. La implementación se desarrolló con asistencia intensiva de IA mediante ChatGPT. El demostrador de este repositorio es una adaptación independiente para explicar el diseño sin redistribuir material del videojuego.

Ni la implementación privada ni esta demostración constituyen productos oficiales. La publicación no implica colaboración, patrocinio ni aprobación por parte de OpenAI, Electronic Arts, los desarrolladores del videojuego o del emulador.

## Derechos y distribución

Los nombres de juegos y herramientas de terceros se mencionan únicamente para identificar el contexto. Sus marcas, código, personajes, audio, imágenes y demás recursos pertenecen a sus respectivos titulares. Este repositorio no incluye ni concede derechos sobre esos materiales. No existe una licencia de código abierto otorgada en este momento; una licencia de reutilización requeriría autorización expresa del titular de los aportes correspondientes.
