import os

details_dir = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/details'
os.makedirs(details_dir, exist_ok=True)

pages = {
    'symbolic-vs-connectionist.md': ('The Symbolic vs. Connectionist Divide Era', 'Historical context of GOFAI and Connectionism dividing AI.', '''```mermaid
graph TD;
    AI[Artificial Intelligence] --> GOFAI[GOFAI / Symbolic AI];
    AI --> NN[Connectionism / Neural Networks];
```'''),
    'loose-software-scaffolding.md': ('The Loose Software Scaffolding Era', 'Integration using wrappers and regex parsing.', '''```mermaid
flowchart LR;
    Model[Neural Network] --Text--> Wrapper[Python Regex Wrapper] --Structured Data--> DB[(Database)];
```'''),
    'differentiable-logic.md': ('The Differentiable Logic & Continuous Relaxation Era', 'Embedding logic into neural network losses.', '''```mermaid
graph LR;
    Logic[First-Order Logic] --> T[t-norm Relaxation];
    T --> Loss[Loss Function];
    NN[Neural Network] --> Loss;
```'''),
    'unified-compiler-locked.md': ('The Unified Compiler-Locked Reinforcement Era', 'Combining RL with a symbolic verification engine.', '''```mermaid
flowchart TD;
    NN[Policy Network] --> Tokens[Step-by-step Thinking];
    Tokens --> Compiler[Symbolic Verifier];
    Compiler --Reward--> RL[RL Optimization];
```'''),
    'type-1-hybrid.md': ('Symbolic-Driven Neural Learning (Type 1 Hybrid)', 'Using knowledge graphs to guide neural learning.', '''```mermaid
graph LR;
    KG[(Knowledge Graph)] --> Data[Synthesize Training Data];
    Data --> NN[Neural Network Encoder];
```'''),
    'type-2-hybrid.md': ('Neural-Guided Symbolic Search (Type 2 Hybrid)', 'Neural networks as heuristic intuition for search.', '''```mermaid
flowchart TD;
    NN[Neural Heuristic] -->|Probabilities| Search[Symbolic Search MCTS/A*];
    Search --> Decision[Optimal Move/Action];
```'''),
    'ltn.md': ('Logic Tensor Networks', 'Fully differentiable mapping of logic onto tensors.', '''```mermaid
graph LR;
    Symbolic[Predicates/Variables] --> Tensor[Continuous Tensors];
    Tensor --> TNorm[t-norm logic ops];
```'''),
    'tool-augmented.md': ('Tool-Augmented Agent Architectures', 'LLMs driving external tool use (MCP).', '''```mermaid
flowchart LR;
    LLM[Language Model] --JSON--> MCP[Orchestration Engine];
    MCP --> Tool1[Terminal];
    MCP --> Tool2[Database];
```'''),
    'prm.md': ('Process-Supervised Step Verifiers (PRMs)', 'Dynamically checking every token step.', '''```mermaid
flowchart LR;
    Step1[Step 1] --> Eval1{PRM Check};
    Eval1 --Pass--> Step2[Step 2];
    Eval1 --Fail--> Reject[Reject Trace];
```'''),
    'paged-attention.md': ('PagedAttention Prefix Cache Locking', 'Optimizing VRAM for branching paths.', '''```mermaid
graph TD;
    Prompt[Shared Prompt Context] -->|Paged Cache| Path1[Reasoning Path 1];
    Prompt -->|Paged Cache| Path2[Reasoning Path 2];
```'''),
    'sparse-gradient.md': ('The Sparse Gradient Stagnation Barrier', 'Overcoming zero-reward problems in early RL.', '''```mermaid
graph LR;
    Base[Supervised Warm-Start] --> RL[Reinforcement Learning];
    RL --> Verified[Verified Policy];
```'''),
    'vram-overload.md': ('The Real-Time Multi-Model VRAM Overload Wall', 'Using FSDP to scale models and tools.', '''```mermaid
graph TD;
    Model[Massive Model] --> FSDP[Fully Sharded Data Parallelism];
    FSDP --> Node1[GPU 1];
    FSDP --> Node2[GPU 2];
```'''),
    'autonomous-swe.md': ('Autonomous Enterprise Software Development', 'Solving coding tickets via compiler-verified loop.', '''```mermaid
flowchart LR;
    Ticket[Code Ticket] --> Model[AI Agent];
    Model --> Edit[Generate Patch];
    Edit --> Test{Compiler Tests};
    Test --Pass--> Done[Complete];
    Test --Fail--> Model;
```'''),
    'hardware-verification.md': ('Mission-Critical Aerospace and Chip Hardware Verification', 'Formal specifications translating from requirements.', '''```mermaid
flowchart TD;
    Req[System Requirements] --> Spec[TLA+/Verilog];
    Spec --> Lean[Interactive Theorem Prover];
```'''),
    'sql-generation.md': ('Automated Corporate Financial Auditing & SQL', 'AI generating robust database queries.', '''```mermaid
flowchart LR;
    User[User Query] --> AI[Model];
    AI --> SQL[(SQL DB)];
    SQL --Error--> AI;
    SQL --Data--> Output[Result];
```''')
}

for filename, (title, desc, diagram) in pages.items():
    filepath = os.path.join(details_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n")
        f.write(f"{desc}\n\n")
        f.write("## Diagram\n\n")
        f.write(f"{diagram}\n\n")
        f.write(f"[Back to README](../README.md)\n")
