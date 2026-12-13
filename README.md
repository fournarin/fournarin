### Hi, I'm Narinthon

Second-year Computer Engineering & Digital Technology (CEDT) student at Chulalongkorn University. I build AI tools that people in operations use every day, and I measure whether they hold up outside a demo. Looking for a summer 2027 internship doing the same.

#### What I've built

**Neo Chat** · CPF Group, May–Jul 2026 · sole engineer

An on-premise RAG assistant that answers factory engineers' Thai or English questions from English-only machine manuals and scanned wiring drawings. Hybrid retrieval (bge-m3 + PostgreSQL full-text, reciprocal-rank fusion, cross-encoder reranking) and an NLI evidence gate that says "not found" instead of guessing, all on one NVIDIA Jetson AGX Orin inside the factory network. Raised answer coverage from 63% to 80% on a 93-question test set and was accepted into production and handed over with runbooks and Thai sign-off forms. *The code belongs to CPF, so it isn't here.*

**[bkk-cctv-dsde](https://github.com/E3-Embed/bkk-cctv-dsde)** · Data Science & Data Engineering course, 6-person team, Aug–Dec 2026 · project lead

Turns 61,319 Bangkok traffic-camera frames into 11,200 camera-hours of vehicle counts, statistically tested findings and a Thai/English BI dashboard ([live](https://e3-dsde-bi.vercel.app/)). I led the team, built the scraping of 5 outside sources (rain, PM2.5, OpenStreetMap, sunrise times, Traffy Fondue reports) behind a cached, retrying client, and wired every part into one `make pipeline` run guarded by 88 tests, including a check that the numbers on the dashboard match pandas. The report also says which questions the data can't answer.

**[predictive-maintenance-dispatch](https://github.com/fournarin/predictive-maintenance-dispatch)** · Individual Study, Aug–Nov 2026

Forecasts when a machine will cross its alarm threshold (mean error 5.4 min vs 13.5 for a baseline), builds work orders only from engineer-approved repair steps, and assigns them to technicians by workload with an OR-Tools CP-SAT planner. I tested whether the planner was worth it over 7,800 simulated shifts: at full staffing it wasn't, short-handed it was, so it shipped. Built with Claude Code under written rules: 139 decision records, CI gates, 1,763 tests.

**[tamra](https://github.com/fournarin/tamra)** · v1.0.0, Dec 2026

Cited Q&A on Thai university regulations that abstains when the evidence isn't there. Hybrid retrieval, a relevance floor and citation enforcement on a small local model (qwen2.5:3b): 76.3% answer accuracy, 91.4% citation correctness, and 92.5% of must-abstain questions refused.

#### Smaller tools

- **[ctx-burn](https://github.com/fournarin/ctx-burn)** · `npx ctx-burn` shows how many tokens Claude Code, Cursor, Codex and other agents load from rule files and MCP servers before your first prompt. Offline, with a GitHub Action that fails CI when the overhead grows.
- **[claymation](https://github.com/fournarin/claymation)** · an agent skill that turns one sentence into a clay stop-motion scene, page or small game in three.js. On npm.
- **[SmartDeskLight](https://github.com/E3-Embed/SmartDeskLight)** · ESP32 desk lamp with closed-loop lux control. I wrote the FreeRTOS gateway firmware and the NETPIE MQTTS link.

#### Tools

Python · SQL · pandas · TypeScript · FastAPI · PostgreSQL / pgvector · Qdrant · Next.js · n8n · Google Apps Script · OR-Tools · YOLO · Docker · CUDA / Jetson · C++ · Claude Code

[narinthon.fw@gmail.com](mailto:narinthon.fw@gmail.com) · [LinkedIn](https://www.linkedin.com/in/narinthon-y/)
