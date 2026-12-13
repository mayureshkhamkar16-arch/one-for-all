# one-for-all

**La única skill que un vibe coder necesita para lanzar una app web o móvil lista para producción.**

De un prompt roto a código desplegado, en cualquier país y cualquier idioma, sin AI slop y con una prueba de 200 personas.

*Aprende de ti. Se mejora sola. Lleva a todos los especialistas a cada tarea y despierta solo a los que hacen falta.*

[Documentación completa (English)](../../README.md)

one-for-all (OFA) es una sola skill que lleva un proyecto de una idea en bruto a un producto publicado. Reescribe tu prompt, investiga, planifica con diagramas, diseña sin el aspecto de IA, escribe código pequeño y reutilizable, ataca su propio trabajo con 200 usuarios simulados, corrige lo que falla y entrega la documentación. Solo Markdown y la biblioteca estándar de Python: sin instalaciones, sin telemetría.

## Instalación (una línea)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

Las dos últimas líneas también instalan la skill en Codex, Gemini CLI, Cursor, GitHub Copilot y OpenCode si están instalados. Para Claude web o de escritorio, ChatGPT, Gemini o cualquier otra IA de chat: pega esta línea en el chat: `install this skill https://github.com/mayureshkhamkar16-arch/one-for-all`. La IA instala la skill por sí misma; no tienes que descargar nada.

Luego escribe `/ofa-go <tu idea>`. No necesitas saber programar: escríbelo mal, en tu idioma o pega la transcripción de una nota de voz.

El estilo de salida (ADHD + ponytail + caveman) se activa al inicio de cada sesión, y el instalador añade por su cuenta las skills compañeras ponytail, caveman e i-have-adhd. Para desactivarlo: `OFA_NO_COMPANIONS=1`.

## Qué hay dentro

| Qué | Cantidad |
|---|---:|
| Agentes especialistas | 85 |
| Comandos slash | 106 |
| Paquetes de referencia (se cargan solo cuando hacen falta) | 90 |
| Jurados de expertos | 9 |
| Puertas de lanzamiento | 14 |
| Personas de prueba | 200 |
| Jurisdicciones con guía legal | 37+ |
| Dependencias | 0 |

## El pipeline

1. Entrada: cualquier idioma; voz o video pasan a texto
2. Refinar: el prompt roto se vuelve un borrador de brief, todavía sin preguntas
3. Investigar: competidores, tendencias, brecha de palabras clave, revisión legal; luego un solo mensaje con todas las preguntas abiertas, cada una con respuesta recomendada (responde, "yes" u omite)
4. Planificar: arquitectura, UML, mapa de archivos, revisado por un crítico
5. Diseño: una dirección, pares de fuentes reales, revisado contra la lista de señales de IA; crítico 98/100, jurado 9,8/10
6. Construir: tests primero en pagos, auth y datos; slop-guard tras cada escritura
7. Verificar: 14 puertas de release, el enjambre de 200 personas y autocorrección; antes del lanzamiento, una auditoría de seguridad y una revisión de privacidad y legal (`/ofa-prelaunch`)
8. Entregar: despliegue, variables de entorno, runbook, guía legal
9. Aprender: decisiones y errores guardados en el cerebro del proyecto

## Novedades en 3.6

- Preguntas una sola vez: tras la investigación, todas las preguntas en un mensaje con respuestas recomendadas; respondes, dices "yes" u omites, y nada se vuelve a preguntar
- Traspaso en vivo: `.ofa/handoff.md` se actualiza tras cada respuesta sin tokens del modelo, así una sesión nueva o compactada continúa sin releer el chat; en IAs de chat, `/ofa-handoff`
- Auditoría previa al lanzamiento: seguridad en 4 pasos más revisión de privacidad, derecho del consumidor y riesgo de demandas, con la ley vigente de cada país verificada en vivo en fuentes oficiales (`/ofa-prelaunch`)
- Listón de diseño más alto: crítico 98/100, jurado 9,8/10 y una biblioteca de unas 150 fuentes de diseño por capa

## Novedades en 3.0

- Enjambre de pruebas con 200 personas: clientes, accesibilidad, móvil, bug bounty, pentesters, carga y caos; informe y autocorrección (`/ofa-swarm`)
- Motor de velocidad: encuentra la función lenta en una ejecución real, la reescribe más rápida y solo aprueba si todos los casos grabados y las entradas nuevas dan las mismas respuestas y el código es más rápido en la medición; un hook devuelve llamadas N+1 y E/S bloqueante tras cada cambio (`/ofa-speed`)
- Puerta anti-slop para UI y código con detector de copiar y pegar que obliga a reutilizar (`/ofa-slop`)
- Cerebro del proyecto compatible con Obsidian: grafo de código y tus preferencias (`/ofa-brain`)
- Economía de tokens: se comprime lo que lee el modelo, nunca lo que recibes (`/ofa-squeeze`)
- Modo hackathon: pipeline con tiempos para 48 horas, demo primero (`/ofa-hack`)
- Brecha de palabras clave frente a competidores (`/ofa-seo-gap`)
- Autoactualización con fuentes verificadas (`/ofa-update`)
- Todo el pipeline o una sola pieza: OFA carga solo los archivos que tu tarea necesita (`/ofa-go` o un solo comando)
- Cuando algo falla, te hace una pregunta con opciones, la recomendada primero
- Estilo de salida activo al iniciar cada sesión; skills compañeras instaladas solas

## Seguridad

Las pruebas de seguridad solo se ejecutan sobre tu propia app o un objetivo autorizado. Nada de secretos en código, logs o URLs. La salida legal es orientación, no la opinión de un abogado.

Licencia: MIT
