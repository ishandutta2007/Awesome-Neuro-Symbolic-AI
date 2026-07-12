# The Unified Compiler-Locked Reinforcement Era

Combining RL with a symbolic verification engine.

## Diagram

```mermaid
flowchart TD;
    NN[Policy Network] --> Tokens[Step-by-step Thinking];
    Tokens --> Compiler[Symbolic Verifier];
    Compiler --Reward--> RL[RL Optimization];
```

[Back to README](../README.md)
