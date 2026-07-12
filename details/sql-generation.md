# Automated Corporate Financial Auditing & SQL

AI generating robust database queries.

## Diagram

```mermaid
flowchart LR;
    User[User Query] --> AI[Model];
    AI --> SQL[(SQL DB)];
    SQL --Error--> AI;
    SQL --Data--> Output[Result];
```

[Back to README](../README.md)
