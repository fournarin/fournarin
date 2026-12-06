### Hi, I'm Narinthon 👋

Second-year Computer Engineering & Digital Technology (CEDT) student at Chulalongkorn University. I build AI systems that hold up outside a demo, and I measure whether they do.

#### What I've built

**Neo Chat** · CPF Group, May–Jul 2026 · sole engineer

An on-premise RAG assistant that answers factory engineers' Thai or English questions from English-only machine manuals and scanned wiring drawings. Hybrid retrieval (bge-m3 + PostgreSQL full-text, reciprocal-rank fusion, cross-encoder reranking) and an NLI evidence gate that says "not found" instead of guessing, all on one NVIDIA Jetson AGX Orin inside the factory network. Raised answer coverage from 63% to 80% and was accepted into production. *The code belongs to CPF, so it isn't here.*

**[predictive-maintenance-dispatch](https://github.com/fournarin/predictive-maintenance-dispatch)** · Individual Study, Aug–Nov 2026

Forecasts machine faults from signals, builds work orders only from engineer-approved repair steps with a page citation on every step, and assigns them by technician load with an OR-Tools CP-SAT planner. Built with Claude Code under written rules: 139 decision records, CI gates, 1,763 tests, every result reproducible from a script.

**[bkk-cctv-dsde](https://github.com/E3-Embed/bkk-cctv-dsde)** · Data Science & Data Engineering course, 6-person team, Dec 2026 · project lead

Turns 60,000+ Bangkok traffic-camera frames into vehicle counts, statistically tested findings and a bilingual BI dashboard ([live](https://e3-dsde-bi.vercel.app/)). I led the team, built the scraping of 5 external sources (rain, PM2.5, OpenStreetMap, sunrise times, Traffy Fondue reports) behind a cached, retrying client, and integrated every part into one `make pipeline` run guarded by 88 tests. A fine-tuned YOLO26s counts vehicles inside per-camera road regions; findings use permutation tests and K-means, and the report says which questions the data cannot answer.

**[SmartDeskLight](https://github.com/E3-Embed/SmartDeskLight)** · Embedded Systems course team project, 2026

An ESP32 desk lamp that adjusts light to the task with servo-driven filters and closed-loop lux control. I wrote the FreeRTOS gateway firmware: the control loop, ESP-NOW links to the sensor node, an INA219 power driver, and NETPIE MQTTS with certificate pinning.

**[tamra](https://github.com/fournarin/tamra)** · v1.0.0, Dec 2026

Cited document Q&A on Thai university regulations that abstains when the evidence isn't there, built with Claude Code from design records. Hybrid retrieval, a relevance floor and citation enforcement on a small local model (qwen2.5:3b): 76.3% answer accuracy, 91.4% citation correctness, and 92.5% of must-abstain questions refused.

#### Tools

Python · pandas · TypeScript · C++ · FastAPI · PostgreSQL / pgvector · Qdrant · Next.js · YOLO · Docker · CUDA / Jetson · ESP32 / FreeRTOS · OR-Tools · Claude Code

📫 [narinthon.fw@gmail.com](mailto:narinthon.fw@gmail.com) · [LinkedIn](https://www.linkedin.com/in/narinthon-y/)
