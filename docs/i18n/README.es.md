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

Guárdala una vez en Claude (Settings, Capabilities, Skills) y funciona en cada chat y en Claude Code con la misma cuenta. El instalador deja `one-for-all.zip` en tu carpeta Downloads. Cualquier comando se ejecuta así: `/one-for-all go <task>`. El mismo archivo funciona en ChatGPT y Gemini: súbelo una vez en la página Skills (Create, Upload).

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

Las dos últimas líneas también instalan la skill en Codex, Gemini CLI, Cursor, GitHub Copilot y OpenCode si están instalados. Para Claude web o de escritorio, ChatGPT o cualquier IA de chat que acepte archivos: descarga [`one-for-all-claude-ai.zip`](https://github.com/mayureshkhamkar16-arch/one-for-all/releases/latest/download/one-for-all-claude-ai.zip) y súbelo (en Claude: Configuración, Capacidades, Skills), o adjúntalo y escribe: "Descomprime esto, lee one-for-all/SKILL.md y síguelo."

Luego escribe `/ofa-go <tu idea>`. No necesitas saber programar: escríbelo mal, en tu idioma o pega la transcripción de una nota de voz.

El estilo de salida (ADHD + ponytail + caveman) se activa al inicio de cada sesión, y el instalador añade por su cuenta las skills compañeras ponytail, caveman e i-have-adhd. Para desactivarlo: `OFA_NO_COMPANIONS=1`.

## Qué hay dentro

| Qué | Cantidad |
|---|---:|
| Agentes especialistas | 84 |
| Comandos slash | 82 |
| Paquetes de referencia (se cargan solo cuando hacen falta) | 89 |
| Jurados de expertos | 9 |
| Puertas de lanzamiento | 14 |
| Personas de prueba | 200 |
| Jurisdicciones con guía legal | 37+ |
| Dependencias | 0 |

## El pipeline

1. Entrada: cualquier idioma; voz o video pasan a texto
2. Refinar: el prompt roto se vuelve un brief preciso que confirmas
3. Investigar: competidores, tendencias, brecha de palabras clave, revisión legal
4. Planificar: arquitectura, UML, mapa de archivos, revisado por un crítico
5. Diseñar: una dirección, tipografías reales, revisado contra la lista de señales de IA
6. Construir: tests primero en pagos, auth y datos; slop-guard tras cada escritura
7. Verificar: 14 puertas de release y el enjambre de 200 personas, autocorrección
8. Entregar: despliegue, variables de entorno, runbook, guía legal
9. Aprender: decisiones y errores guardados en el cerebro del proyecto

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
