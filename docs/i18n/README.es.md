# one-for-all

**Escribe la idea. Obtén un producto probado y listo para desplegar. Cualquier idioma, cualquier stack, cualquier país.**

[Documentación completa (English)](../../README.md)

one-for-all (OFA) es una sola skill que lleva un proyecto de una idea en bruto a un producto publicado. Reescribe tu prompt, investiga, planifica con diagramas, diseña sin el aspecto de IA, escribe código pequeño y reutilizable, ataca su propio trabajo con 200 usuarios simulados, corrige lo que falla y entrega la documentación. Solo Markdown y la biblioteca estándar de Python: sin instalaciones, sin telemetría.

## Instalación (una línea)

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

Luego escribe `/ofa-go <tu idea>`. No necesitas saber programar: escríbelo mal, en tu idioma o pega la transcripción de una nota de voz.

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
- Puerta anti-slop para UI y código con detector de copiar y pegar que obliga a reutilizar (`/ofa-slop`)
- Cerebro del proyecto compatible con Obsidian: grafo de código y tus preferencias (`/ofa-brain`)
- Economía de tokens: se comprime lo que lee el modelo, nunca lo que recibes (`/ofa-squeeze`)
- Modo hackathon: pipeline con tiempos para 48 horas, demo primero (`/ofa-hack`)
- Brecha de palabras clave frente a competidores (`/ofa-seo-gap`)
- Autoactualización con fuentes verificadas (`/ofa-update`)

## Seguridad

Las pruebas de seguridad solo se ejecutan sobre tu propia app o un objetivo autorizado. Nada de secretos en código, logs o URLs. La salida legal es orientación, no la opinión de un abogado.

Licencia: MIT
