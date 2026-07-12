# PagedAttention Prefix Cache Locking

Optimizing VRAM for branching paths.

## Diagram

```mermaid
graph TD;
    Prompt[Shared Prompt Context] -->|Paged Cache| Path1[Reasoning Path 1];
    Prompt -->|Paged Cache| Path2[Reasoning Path 2];
```

[Back to README](../README.md)
