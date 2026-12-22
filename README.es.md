[🇺🇸 Read in English](./README.md) | **🇬🇹 Español**

# Hola, soy Jorge 👋

**Senior AI Software Engineer · Software Architect** — Ciudad de Guatemala 🇬🇹

Me gusta llevar una idea del diagrama a producción, y últimamente ese camino va **del storefront a los agentes**: poner LLMs a trabajar dentro de productos reales, no solo en demos.

```mermaid
flowchart LR
    A["💡 Problema del cliente"] --> B["📐 Arquitectura"]
    B --> C["⚙️ TypeScript · Go · Python · AWS"]
    C --> D["🤖 LLMs · tool calling · RAG"]
    D --> E["🚀 Producción"]
    E -. "medir, calibrar, repetir" .-> A
```

## Cosas que he puesto en producción

**🛡️ Un marketplace que se modera solo**
La revisión manual consumía el tiempo del equipo. Un pipeline con LLMs en Python + AWS Lambda redujo esa carga en **~80%**.

**🛒 Un e-commerce headless, desde cero**
Lideré un squad de 12 personas con Next.js, un BFF en Node.js y microservicios en Go. Primera versión en producción en **~5 meses**.

**💬 [Un AI Copilot para chat en vivo](https://www.cliengo.com/ia-copilot-chatbots)**
Lo llevé desde las conversaciones con clientes hasta el lanzamiento: resúmenes, ajuste de tono y análisis de sentimiento con tool calling. Generó upgrades de suscripción.

**🧩 Partir un monolito frontend**
Migración a microfrontends con Module Federation, **duplicando la frecuencia de despliegue**.

## Cómo construyo

- **Con agentes, a propósito:** Claude Code, Codex, subagentes, servidores MCP e instrucciones de repositorio que todo un equipo puede compartir.
- **Con evidencia:** evaluación y calibración de modelos para la IA; logs, trazas y correlation IDs para todo lo demás.
- **Cerca de la gente:** clientes, Producto, UX y Operaciones, con mentoría en el camino.

Este repo es uno de esos experimentos: [un workflow multi-agente que redacta y critica este perfil](./ABOUT.es.md).

## En el escenario 🎤

- [**Serverless en AWS con SST**](https://sessionize.com/jorge-figueroa-gt/) — AWS Community Day Guatemala 2025
- [**Tu propio chatbot con Amazon Bedrock y Claude**](https://sessionize.com/jorge-figueroa-gt/) — AWS Community Day Guatemala 2024

También comparto contenido tech en [TikTok](https://www.tiktok.com/@jorgefi_dev).

---

**Hablemos:** [jorgefi.site](https://www.jorgefi.site/es) · [LinkedIn](https://www.linkedin.com/in/jorge-figueroa-gt/) · [X](https://x.com/JorgeFi18) · [Email](mailto:jorgefigueroa1897@gmail.com)
