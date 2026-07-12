# Neural-Guided Symbolic Search (Type 2 Hybrid)

Neural networks as heuristic intuition for search.

## Diagram

```mermaid
flowchart TD;
    NN[Neural Heuristic] -->|Probabilities| Search[Symbolic Search MCTS/A*];
    Search --> Decision[Optimal Move/Action];
```

[Back to README](../README.md)
