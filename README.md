### Hi, I'm Narinthon 👋

Second-year Computer Engineering & Digital Technology (CEDT) student at Chulalongkorn University. I build AI systems that hold up outside a demo, and I measure whether they do.

#### What I've built

**Neo Chat** · CPF Group, May–Jul 2026 · sole engineer

An on-premise RAG assistant that answers factory engineers' Thai or English questions from English-only machine manuals and scanned wiring drawings. Hybrid retrieval (bge-m3 + PostgreSQL full-text, reciprocal-rank fusion, cross-encoder reranking) and an NLI evidence gate that says "not found" instead of guessing, all on one NVIDIA Jetson AGX Orin inside the factory network. Raised answer coverage from 63% to 80% and was accepted into production. *The code belongs to CPF, so it isn't here.*

**[predictive-maintenance-dispatch](https://github.com/fournarin/predictive-maintenance-dispatch)** · Individual Study, Aug–Nov 2026

Forecasts machine faults from signals, builds work orders only from engineer-approved repair steps with a page citation on every step, and assigns them by technician load with an OR-Tools CP-SAT planner. Built with Claude Code under written rules: 120+ decision records, CI gates, 1,700+ tests, every result reproducible from a script.

**[tamra](https://github.com/fournarin/tamra)** · in progress

A from-scratch rebuild of cited document Q&A on Thai university regulations, with a measured refusal rate. Design records first; the retrieval pipeline is the current phase.

#### Tools

Python · TypeScript · FastAPI · PostgreSQL / pgvector · Qdrant · Next.js · Docker · CUDA / Jetson · OR-Tools · Claude Code

📫 [LinkedIn](https://www.linkedin.com/in/narinthon-y/)
