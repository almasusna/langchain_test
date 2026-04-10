# Here are step to build AI Agent Systems

1. Threat model scope
   Spend 20 mins on thinking - what can go wrong that can have huge impact on me and my clients

2. Domain modeling (requirement analysis) -> RESEARCH STATE MACHINE

Mapping real-world business concepts into structured understanding.
For each core entity I need to capture

- functional requirements (what users can do with this entity)
- states (what can this entity be over time)
- transitions (what triggers movement b/w transitions)

EX:
Entity: [Name]

    Roles & actions:
    - Admin can: ...
    - User can: ...

    States: draft → active → suspended → deleted

    Transitions:
    - draft → active: triggered by [what], unlocks [what]
    - active → suspended: triggered by [what], blocks [what]
    - suspended → active: triggered by [what]
    - any → deleted: triggered by [what], requires [what condition]

    Unhappy paths:
    - What if [action] fails?
    - What if [external dependency] is unavailable?

3. Database design
   Design for change! Think ahead what might change over time and design so that migration will not be too painfull.

4. Basic CRUD functions (Data access layer/ Repository layer)

5. Business logic endpoints (Service + API layer)
   Each endpoint will call CRUD functions plus: rules, validation, state transitions and side effects

6. Error and Boundry design
   Answers to the question when dependencies fail, how my system will react?
   Here are categories of boundaries:

- External: LLM API, third party API
- Data bounaries: user input, API responses
- Agent boundaries: tool selection, etc.

For each boundary I need to answer this: 1. What can go wrong? 2. How do I detect it? 3. What my system will do with it?

The deliverable for Step 6:
A simple table. One row per external boundary:

| Boundary   | Failure Modes               | Detection            | Response                        |
| ---------- | --------------------------- | -------------------- | ------------------------------- |
| LLM API    | down, timeout, rate limit   | status code, timeout | retry x2, then fail cleanly     |
| ERP tool   | down, bad shape, empty data | Zod schema, timeout  | fail cleanly, log full response |
| User input | malformed, missing fields   | validation schema    | reject with clear message       |

7. Prompt Design
   Add versioning to the prompts. Easier to track when agent behaves wrong.

8. Tool Design
   Write good tool desciptions with descriptions of the tool args.
   IMPORTANT: write failure contracts -> what agent should do if tool fails?
   For each tool define:

- what failure response look like?
- what agent should do with it? retry or tell the user or call a different tool
  Write in tool description itself.

## Observability - logging for steps 3, 5, 8

9. Connect to interface
