<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Narinthon Yangngam. AI tools for operations, measured outside the demo. Open to summer 2027 internships in Bangkok or Samut Prakan.">
</picture>

<p>
<a href="mailto:narinthon.fw@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/email-dark.svg"><img src="assets/email-light.svg" height="38" alt="Email narinthon.fw@gmail.com"></picture></a>&nbsp;<a href="https://www.linkedin.com/in/narinthon-y/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/linkedin-dark.svg"><img src="assets/linkedin-light.svg" height="38" alt="LinkedIn"></picture></a>&nbsp;<a href="https://www.npmjs.com/~fournarin"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/npm-dark.svg"><img src="assets/npm-light.svg" height="38" alt="npm packages"></picture></a>
</p>

Second-year Computer Engineering & Digital Technology (CEDT) student at Chulalongkorn University. I build AI tools for operations teams, like a shift-lead desk for a parcel sort center and a RAG assistant now in production at a factory, and I measure whether they hold up outside a demo. Looking for a summer 2027 internship doing the same.

### What I've built

<a href="https://github.com/fournarin/sortdesk"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sortdesk-dark.svg"><img src="assets/sortdesk-light.svg" width="100%" alt="sortdesk, personal project, December 2026, live demo. Shift-lead desk for a simulated parcel sort center. 89.0% of parcels on time with the CP-SAT plan, 165 of 212 late-truck causes right, 32 of 34 evals passed in all 3 trials."></picture></a>

A desk for the shift lead of a simulated parcel sort center (one cross-belt sorter, ~100k parcels a day, twice that on 12.12): live KPIs, an agent that explains in Thai or English why a truck will miss its cut-off, and a staffing planner ([live demo](https://sortdesk.onrender.com)). I simulated 28 days with an answer key, every scan plus 19 injected incidents linked to the parcels they made late, kept in a schema the agent can't read, so its answers can be graded by code. Over 12–14 Dec the CP-SAT plan got 89.0% of parcels onto their truck vs 87.7% with the old rule and 86.3% with no moves, and the agent named the right cause for 165 of 212 late trucks in two held-out weeks. It runs on a read-only database role, any number no tool returned sends the reply back, and a staff move is queued only after the lead confirms. 32 of 34 eval questions pass in all 3 trials, including all 10 prompt injections. On the live demo it also answers in a LINE chat. *All data is synthetic.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/neo-chat-dark.svg">
  <img src="assets/neo-chat-light.svg" width="100%" alt="Neo Chat, CPF Group, May to July 2026, sole engineer. On-premise RAG for factory engineers. Answer coverage went from 63% to 80% on a 93-question test set.">
</picture>

An on-premise RAG assistant that answers factory engineers' Thai or English questions from English-only machine manuals and scanned wiring drawings. Hybrid retrieval (bge-m3 + PostgreSQL full-text, reciprocal-rank fusion, cross-encoder reranking) and an NLI evidence gate that says "not found" instead of guessing, all on one NVIDIA Jetson AGX Orin inside the factory network. Raised answer coverage from 63% to 80% on a 93-question test set and was accepted into production and handed over with runbooks and Thai sign-off forms. *The code belongs to CPF, so it isn't here.*

<a href="https://github.com/E3-Embed/bkk-cctv-dsde"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bkk-cctv-dark.svg"><img src="assets/bkk-cctv-light.svg" width="100%" alt="bkk-cctv-dsde, Data Science and Data Engineering course, 6-person team, project lead. 61,319 Bangkok traffic-camera frames turned into 11,200 camera-hours of vehicle counts."></picture></a>

Turns 61,319 Bangkok traffic-camera frames into 11,200 camera-hours of vehicle counts, statistically tested findings and a Thai/English BI dashboard ([live](https://e3-dsde-bi.vercel.app/)). I led the team, built the scraping of 5 outside sources (rain, PM2.5, OpenStreetMap, sunrise times, Traffy Fondue reports) behind a cached, retrying client, and wired every part into one `make pipeline` run guarded by 88 tests, including a check that the numbers on the dashboard match pandas. The report also says which questions the data can't answer.

<a href="https://github.com/fournarin/predictive-maintenance-dispatch"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pm-dispatch-dark.svg"><img src="assets/pm-dispatch-light.svg" width="100%" alt="predictive-maintenance-dispatch, Individual Study, August to November 2026. Forecast error 5.4 minutes against 13.5 for a baseline."></picture></a>

Forecasts when a machine will cross its alarm threshold (mean error 5.4 min vs 13.5 for a baseline), builds work orders only from engineer-approved repair steps, and assigns them to technicians by workload with an OR-Tools CP-SAT planner. I tested whether the planner was worth it over 7,800 simulated shifts: at full staffing it wasn't, short-handed it was, so it shipped. Built with Claude Code under written rules: 139 decision records, CI gates, 1,763 tests.

<a href="https://github.com/fournarin/tamra"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tamra-dark.svg"><img src="assets/tamra-light.svg" width="100%" alt="tamra, v1.0.0, December 2026. 76.3% answer accuracy, 91.4% citation correctness, 92.5% of must-abstain questions refused."></picture></a>

Cited Q&A on Thai university regulations that abstains when the evidence isn't there. Hybrid retrieval, a relevance floor and citation enforcement on a small local model (qwen2.5:3b): 76.3% answer accuracy, 91.4% citation correctness, and 92.5% of must-abstain questions refused.

### Smaller tools

<p>
<a href="https://github.com/fournarin/ctx-burn"><img src="assets/ctx-burn.svg" width="49%" alt="npx ctx-burn in a terminal: turn-0 tax of about 23,939 tokens, 12% of a 200k window"></a>&nbsp;<a href="https://github.com/fournarin/claymation"><img src="assets/claymation.webp" width="49%" alt="Clay stop-motion scenes made by the claymation skill from one-sentence prompts"></a>
</p>

- **[ctx-burn](https://github.com/fournarin/ctx-burn)** · `npx ctx-burn` shows how many tokens Claude Code, Cursor, Codex and other agents load from rule files and MCP servers before your first prompt. Offline, with a GitHub Action that fails CI when the overhead grows.
- **[claymation](https://github.com/fournarin/claymation)** · an agent skill that turns one sentence into a clay stop-motion scene, page or small game in three.js. On npm. Every clip on the right came from a one-line prompt.
- **[n8n-honest-rag](https://github.com/fournarin/n8n-honest-rag)** · an n8n RAG template that answers "I don't know" instead of guessing. A relevance floor stops weak matches before the model, and a check after it withholds any answer whose quote or number isn't in the cited document.
- **[SmartDeskLight](https://github.com/E3-Embed/SmartDeskLight)** · ESP32 desk lamp with closed-loop lux control. I wrote the FreeRTOS gateway firmware and its MQTTS link to a self-hosted EMQX broker.

### Tools

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="Data: Python, SQL, PostgreSQL, dbt, pandas. AI and retrieval: LangGraph, Gemini, pgvector, Qdrant, YOLO. Automation and apps: n8n, Google Apps Script, FastAPI, Next.js, TypeScript, Claude Code. Systems: OR-Tools CP-SAT, Docker, GitHub Actions, CUDA on Jetson, C++.">
</picture>

<a href="https://github.com/fournarin/fournarin/actions/workflows/stats.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats-light.svg" width="100%" alt="Live numbers: stars on my repos, npm downloads in the last 30 days, and my most recent push"></picture></a>

<p><sub>The graphics here are plain SVG, drawn by a small Python script in this repo (<code>scripts/</code>). The numbers strip refreshes every morning from the GitHub and npm APIs.</sub></p>
