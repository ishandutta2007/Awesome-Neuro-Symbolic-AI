# Autonomous Enterprise Software Development

Solving coding tickets via compiler-verified loop.

## Diagram

```mermaid
flowchart LR;
    Ticket[Code Ticket] --> Model[AI Agent];
    Model --> Edit[Generate Patch];
    Edit --> Test{Compiler Tests};
    Test --Pass--> Done[Complete];
    Test --Fail--> Model;
```

[Back to README](../README.md)
