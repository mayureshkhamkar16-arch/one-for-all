# 33 - Diagrams and system design

One reference, every common diagram. Load before ADR writing, architecture reviews, architecture handoffs, onboarding docs, or any "draw me a picture" request. Pair with `references/34-professional-docs.md` for the surrounding document.

Default rendering language is **Mermaid** because it renders on GitHub, GitLab, Notion, Obsidian, Bitbucket, and VS Code. Use **PlantUML** when a diagram shape Mermaid does not cover is needed. Use **D2** when a graph exceeds 60 nodes. Never ship a PNG of a diagram when the source renders; ship the source.

## Pick the right diagram

| You want to show | Diagram | Rendering |
|---|---|---|
| Static classes and inheritance | Class diagram | Mermaid `classDiagram`, PlantUML |
| Concrete instances at a point in time | Object diagram | PlantUML |
| Deployable units and their wiring | Component diagram | Mermaid `flowchart`, PlantUML |
| A request moving across services | Sequence diagram | Mermaid `sequenceDiagram`, PlantUML |
| Business process or workflow | Activity diagram | Mermaid `flowchart`, BPMN |
| Who uses the system and how | Use case diagram | PlantUML |
| States and transitions of a thing | State diagram | Mermaid `stateDiagram-v2`, PlantUML |
| Physical nodes and what runs on them | Deployment diagram | PlantUML |
| Grouping of modules | Package diagram | PlantUML |
| Timing of parallel activities | Timing diagram | PlantUML |
| Inside of a class or component | Composite structure diagram | PlantUML |
| Messages between parts | Communication diagram | PlantUML |
| A package mix of interactions | Interaction overview diagram | PlantUML |
| New stereotype or tag definition | Profile diagram | PlantUML |
| System in layers of zoom (context, container, component, code) | C4 model | Structurizr, Mermaid |
| Entities and relationships in a database | ER diagram | Mermaid `erDiagram`, PlantUML |
| Data flowing between stores and processes | Data-flow diagram (DFD) | Mermaid `flowchart`, PlantUML |
| Business process across lanes | BPMN | bpmn-js, PlantUML |
| Decision tree | Flowchart | Mermaid `flowchart` |
| Steps over time with dependencies | Gantt | Mermaid `gantt` |
| Journey from the user's point of view | User journey | Mermaid `journey` |
| Idea tree | Mindmap | Mermaid `mindmap` |
| Site layout | Sitemap | Mermaid `flowchart` top-down, FigJam |
| Network | Network topology | D2 with icons, draw.io |
| Infra | Cloud architecture | Cloudcraft, draw.io with AWS/Azure/GCP icons, Mermaid |
| Decisions, actors, outcomes over time | Swimlane | Mermaid `flowchart` with subgraphs |
| Enterprise architecture | ArchiMate | Archi, PlantUML |

## UML 14

### 1. Class diagram

```mermaid
classDiagram
    class Order {
        +int id
        +OrderStatus status
        +place()
        +cancel()
    }
    class Customer {
        +int id
        +string email
        +place(Order)
    }
    Customer "1" --> "*" Order : places
```

Use when: modelling the domain, library API design, teaching a codebase.

Rules: one responsibility per class, name verbs on associations, multiplicities on both ends, prefer composition over inheritance.

### 2. Object diagram

```plantuml
@startuml
object order_7 {
  id = 7
  status = PAID
}
object customer_alice {
  id = 42
  email = alice@example.com
}
customer_alice --> order_7 : placed
@enduml
```

Use when: a confusing bug report mentions specific records; show the snapshot, not the model.

### 3. Component diagram

```mermaid
flowchart LR
    Browser --> API[API Gateway]
    API --> Auth[Auth Service]
    API --> Billing[Billing Service]
    Billing --> Stripe[(Stripe)]
    Billing --> DB[(Postgres)]
```

Use when: showing which services exist and what talks to what. Keep nodes under 12; split into C4 containers if more.

### 4. Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web
    participant A as Auth
    participant D as DB
    U->>W: POST /login
    W->>A: validate(email,pwd)
    A->>D: SELECT user
    D-->>A: row
    A-->>W: token
    W-->>U: Set-Cookie
```

Use when: tracing a request, teaching an auth flow, writing an incident timeline.

Rules: participant order left to right matches initiation; async with `-->>`, sync with `->>`, error branches with `alt` / `else`.

### 5. Activity diagram

```mermaid
flowchart TD
    Start([Start]) --> Validate{Valid?}
    Validate -- no --> Reject([Reject])
    Validate -- yes --> Charge[Charge card]
    Charge --> Notify[Notify user]
    Notify --> End([End])
```

Use when: a workflow has branches, loops, or parallel paths. Prefer BPMN for business audiences.

### 6. Use case diagram

```plantuml
@startuml
left to right direction
actor Customer
actor Admin
rectangle "Shop" {
  usecase "Browse products" as UC1
  usecase "Place order" as UC2
  usecase "Refund order" as UC3
}
Customer --> UC1
Customer --> UC2
Admin --> UC3
@enduml
```

Use when: scoping a product with stakeholders who do not read code.

### 7. State diagram

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted : submit
    Submitted --> Approved : approve
    Submitted --> Rejected : reject
    Approved --> Shipped : ship
    Shipped --> [*]
    Rejected --> [*]
```

Use when: an entity has a lifecycle with meaningful states. Keep states under eight.

### 8. Deployment diagram

```plantuml
@startuml
node "us-east-1" {
  node "ECS" {
    artifact "api.img"
  }
  database "RDS"
}
node "cloudflare" {
  component "CDN"
}
CDN --> api.img
api.img --> RDS
@enduml
```

Use when: planning or documenting prod topology, incident forensics, cost review.

### 9. Package diagram

Show grouping of classes or modules by domain. Arrows are dependencies.

### 10. Timing diagram

Horizontal time, vertical states; show parallel actors and their state changes over time. PlantUML `concise`.

### 11. Composite structure diagram

Zoom inside one class or component to show its ports and parts.

### 12. Communication diagram

Numbered arrows between objects; same information as a sequence diagram but emphasises relationships over time.

### 13. Interaction overview diagram

High-level activity diagram where each node can be another interaction (sequence, communication).

### 14. Profile diagram

Define stereotypes, tagged values, and constraints for a modelling domain. Niche; usually in regulated environments.

## Beyond UML

### C4 model

Four levels of zoom. Each level is a separate diagram.

1. **Context**: the system, its users, its external systems. Who uses it, who is it talking to.
2. **Container**: deployable or runnable units (SPA, API, DB, worker). What are the moving parts.
3. **Component**: inside one container, the modules and how they interact.
4. **Code**: UML class diagram of one component (rarely drawn by hand; let the IDE do it).

Rules: context is always the first slide; container is where most review happens; component is for onboarding; code is for refactor planning.

### ER diagram

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--|{ LINE_ITEM : contains
    PRODUCT ||--o{ LINE_ITEM : "appears in"
    CUSTOMER {
      int id PK
      string email UK
    }
    ORDER {
      int id PK
      int customer_id FK
      int status
      datetime created_at
    }
```

Use when: designing a schema, documenting an existing one, teaching joins.

### Data-flow diagram

Processes, data stores, external entities, data flows. Level 0 is context; level 1 breaks the process; level 2 breaks one sub-process.

### BPMN

Pools, lanes, tasks, events, gateways. Shippable to compliance teams. Use `bpmn-js` or Camunda Modeler for drawing; PlantUML has a basic BPMN syntax.

### Flowchart, swimlane, gantt, mindmap, journey

All supported natively in Mermaid. Each has a specific purpose; do not mix diagram types in one picture.

```mermaid
gantt
    title Launch plan
    dateFormat YYYY-MM-DD
    section Phase 1
    Spec:        2026-12-01, 7d
    Build:       2026-12-08, 14d
    section Phase 2
    Beta:        after Build, 10d
    GA:          after Beta, 1d
```

### Network topology, cloud architecture

Prefer draw.io or Cloudcraft when the audience expects vendor icons. D2 with icon packs when Markdown rendering matters more.

### ArchiMate

For enterprise architecture. Three layers (business, application, technology), stereotyped boxes and arrows. Draw in Archi; export to PNG.

## Further reading

- donnemartin/system-design-primer (CC BY-SA 4.0, ideas only): scalability, caching, load balancing, queues, consistency trade-offs, back-of-envelope numbers. Link it in HLD docs; do not copy its text.

## Rules the orchestrator follows

- Pick the smallest diagram that answers the question.
- Mermaid first. PlantUML second. D2 third. Image export last.
- Always include a legend when non-standard shapes appear.
- Node count ≤ 12 per view; split into subgraphs if more.
- Name the arrow with a verb; the direction states the subject.
- Colors are decoration unless they mean something; if colored, declare a legend.
- Pair every diagram with two paragraphs: what it shows, and the three assumptions that made it true.
- Store every diagram in the source document (ADR, RFC, PRD). The `.ofa/maps/` folder holds generated repo-wide ones.

## Model routing (reference 25)

- Pick diagram type and compose first draft: L.
- Review labels, arrow directions, correctness against code: M.
- Novel composite structure or ArchiMate for enterprise architecture: XL.
