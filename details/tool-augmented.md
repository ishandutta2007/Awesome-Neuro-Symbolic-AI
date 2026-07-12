# Tool-Augmented Agent Architectures

LLMs driving external tool use (MCP).

## Diagram

```mermaid
flowchart LR;
    LLM[Language Model] --JSON--> MCP[Orchestration Engine];
    MCP --> Tool1[Terminal];
    MCP --> Tool2[Database];
```

[Back to README](../README.md)
