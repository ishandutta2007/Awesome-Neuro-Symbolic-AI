# Process-Supervised Step Verifiers (PRMs)

Dynamically checking every token step.

## Diagram

```mermaid
flowchart LR;
    Step1[Step 1] --> Eval1{PRM Check};
    Eval1 --Pass--> Step2[Step 2];
    Eval1 --Fail--> Reject[Reject Trace];
```

[Back to README](../README.md)
