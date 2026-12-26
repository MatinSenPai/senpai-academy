<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <strong>Español</strong> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Aprende lo que quieras con tu propio agente de IA</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[Descargar el paquete inicial](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.0/academy-starter.zip)** · [▶ Vídeo en inglés · 58 s](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.0#film)

Descomprime el ZIP. Para empezar solo necesitas tu agente y los archivos Markdown. Python es opcional.

Abre la carpeta del proyecto con un asistente que pueda leer Markdown. Pídele que lea [AGENTS.md](../../AGENTS.md) y cuéntale qué quieres aprender. Puedes elegir por separado el idioma de las explicaciones, las fuentes y los apuntes. Para ver todas las opciones, pide el menú o escribe `/academy`.

Si solo tienes un chat, pega las instrucciones de [CHAT.md](../../adapters/CHAT.md) y describe tu objetivo sin pedir que abra archivos.

<details>
<summary>Clonar los ejemplos y las herramientas opcionales sin el historial completo</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## Prueba un ejercicio

Si empiezas de cero, pide «Enséñame un ejemplo breve y luego déjame intentar un paso». Si prefieres practicar directamente, usa este mensaje.

```text
Lee AGENTS.md. Quiero practicar inglés. Haz de recepcionista de un hotel que no encuentra mi reserva. Empieza en inglés, espera mi respuesta y dame comentarios en español. No guardes nada.
```

Puedes hacer una pregunta o practicar directamente. Si te atascas, prueba con «Dame una sola pista y deja que lo intente de nuevo».

También puedes depurar un bucle en Python, interpretar una gráfica de física o ensayar una entrevista de trabajo.

## Prepara un curso

El mentor te ayuda a concretar el objetivo y te presenta una propuesta breve. Cuando la apruebes, puedes hacer una prueba de nivel o saltártela. Después verás el recorrido completo y el primer capítulo en detalle.

## Retoma la sesión

Puedes trabajar solo en el chat. Si autorizas el guardado, elige una carpeta privada fuera del proyecto o una subcarpeta de tu [bóveda de Obsidian](../../OBSIDIAN.md). Pide que se guarden el intento y las pistas recibidas. Para continuar, indica el nombre del curso. Si prefieres prescindir de los archivos, pide un resumen para pegarlo en el próximo chat. Al terminar el curso, puedes optar por repasar cuando vuelvas.

Si usaste una pista, pide otro ejercicio y resuélvelo sin ayuda. Puedes terminar el curso sin el reto final. Para demostrar que dominas el tema, tendrás que superarlo.

<p align="center"><a href="#start">Empezar</a> · <a href="#uses">Usos</a> · <a href="#lesson">Lección</a> · <a href="#course">Recorrido</a> · <a href="#notebook">Volver</a> · <a href="#faq">Preguntas frecuentes</a></p>

<a id="start"></a>

## Empieza aquí

1. Descarga y descomprime el paquete inicial, o usa las instrucciones para chat.
2. Abre en tu agente la carpeta que contiene `AGENTS.md`.
3. Describe tu objetivo y qué quieres poder hacer por tu cuenta.

No necesitas instalar Python ni Obsidian para comenzar. Tu agente necesita su propio acceso a un modelo.

<a id="uses"></a>

## ¿Qué puedes aprender?

| Objetivo | Ejemplo |
| --- | --- |
| Programación | Aprende Python o Rust con un proyecto pequeño y escribe tú el primer paso. |
| Idiomas | Practica francés o inglés en situaciones reales y recibe correcciones después de intentar. |
| Escuela y universidad | Estudia física, matemáticas o un resumen de investigación separando pruebas e hipótesis. |
| Exámenes | Resuelve problemas nuevos parecidos al examen con las respuestas ocultas. |
| Redes y computación | Sigue una petición HTTP o un paquete de red paso a paso. |
| Habilidades sociales | Practica entrevistas o conversaciones difíciles con comentarios concretos. |

<a id="course"></a>

## Así funciona un curso largo

Para un objetivo serio, el mentor muestra primero un Blueprint visible y espera tu aprobación. Después pregunta **por separado** si puede crear la carpeta del curso en Academy, mostrando la ruta, los archivos y la opción de continuar solo en el chat. Tras aceptar el almacenamiento, pregunta por separado si quieres apuntes enlazados o un cuaderno continuo. Luego pregunta si ya tienes Obsidian o si quieres una propuesta de instalación. No escribe apuntes ni instala software sin permiso explícito. Markdown siempre es suficiente.

La carpeta del proyecto de programación se mantiene separada de los registros del curso. Crear archivos, ejecutar código e instalar herramientas requieren permisos propios. Una pregunta breve o un ejercicio no obliga a completar toda la admisión del curso.

<a id="notebook"></a>

## Pausa y vuelve cuando quieras

Elige un resumen para copiar o autoriza una carpeta privada fuera del proyecto. Si no autorizas archivos, puedes continuar con chat y Markdown. Guarda intentos y pistas solo después de aprobarlo. No compartas archivos ni historial de aprendizaje sin decidirlo.

<a id="faq"></a>

## Preguntas frecuentes

<details><summary>¿El agente me recuerda automáticamente?</summary>

No hay sincronización automática entre agentes. La carpeta del curso, los apuntes y Obsidian son decisiones separadas que requieren permiso. Revisa los archivos antes de compartirlos.
</details>

<details><summary>¿Puedo usar otro agente?</summary>

Sí. Usa un agente que pueda leer la carpeta del proyecto o `CHAT.md`. Pídele que lea `AGENTS.md` y que diga claramente si no tiene acceso.
</details>

<details><summary>¿El reto final es obligatorio?</summary>

Puedes terminar el curso sin hacerlo. Para confirmar dominio necesitas superar un reto final independiente.
</details>

<a id="lesson"></a>

## Una lección breve

Un precio de 100 sube un 20 % y después baja un 20 % del precio nuevo. ¿El resultado queda por encima de 100, por debajo o exactamente en 100? Haz una predicción antes de abrir la respuesta.

<details><summary>Comprobar la respuesta</summary>

El precio nuevo es 120. El descuento es el 20 % de 120, es decir, 24. El resultado es **96**. Los porcentajes son iguales, pero la cantidad inicial cambió.
</details>

## Guía y enlaces útiles

[Habilidades de enseñanza](../../skills/README.md) · [Guía de Obsidian](../../OBSIDIAN.md) · [Permisos y privacidad](../../docs/PERMISSIONS.md) · [Actualizaciones y recuperación](../../UPDATES.md) · [Pruebas](../../tests/acceptance.md)

## Contribuir

MatinSenPai mantiene este proyecto. Abre un Issue para errores o sugerencias. No envíes Pull Requests.


## Licencia

SenPai Academy es un proyecto independiente bajo la [Apache License 2.0](../../LICENSE).

[Informar de un problema o sugerir una mejora](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
<a id="guide"></a>

## Guía del proyecto

Consulta el protocolo, los permisos y la privacidad en los archivos enlazados. [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## Contribuir

MatinSenPai mantiene este proyecto. Abre un Issue para errores o sugerencias, no un Pull Request.

<a id="license"></a>

## Licencia

SenPai Academy usa la licencia Apache-2.0. [LICENSE](../../LICENSE)
