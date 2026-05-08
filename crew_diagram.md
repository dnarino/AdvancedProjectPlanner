# Project Planning, Estimation & Allocation Crew Architecture

```mermaid
flowchart LR
    %% Define Styles
    classDef agent fill:#1a1a1a,stroke:#333,stroke-width:2px,color:#fff,rx:5px,ry:5px
    classDef task fill:#ffffff,stroke:#333,stroke-width:2px,color:#000,rx:10px,ry:10px
    classDef output fill:#f9f9f9,stroke:none,color:#555,text-align:left
    
    %% Agents
    A1["🧑‍💼 The Ultimate<br>Project Planner"]:::agent
    A2["🧑‍💻 Expert Estimation<br>Analyst"]:::agent
    A3["🧑‍🏫 Resource Allocation<br>Strategist"]:::agent
    
    %% Tasks
    T1["Task Breakdown"]:::task
    T2["Time & Resource<br>Estimation"]:::task
    T3["Resource<br>Allocation"]:::task

    %% Outputs (Bullet points)
    O1["• Break project into tasks<br>• Define scope & timeline<br>• Create Gantt chart"]:::output
    O2["• Evaluate complexity<br>• Estimate time & effort<br>• Summarize risks"]:::output
    O3["• Match tasks to skills<br>• Balance workloads<br>• Explain rationale"]:::output

    %% Link Agents to Tasks
    A1 -.-> T1
    A2 -.-> T2
    A3 -.-> T3

    %% Link Tasks to Outputs
    T1 --- O1
    T2 --- O2
    T3 --- O3

    %% Sequential Flow between Tasks
    T1 ===>|Passes Task List| T2
    T2 ===>|Passes Estimates| T3

    %% Grouping Box
    subgraph "Project Planning, Estimation & Allocation Crew"
        A1
        A2
        A3
        T1
        T2
        T3
        O1
        O2
        O3
    end
    
    style "Project Planning, Estimation & Allocation Crew" fill:#f1f1f1,stroke:#ccc,stroke-width:2px,rx:10px,ry:10px
```
