<picture><source media="(prefers-color-scheme: dark)" srcset="assets/v6/clips-dark.webp"><img src="assets/v6/clips-light.webp" width="100%" alt="Black and white clips of Lana Del Rey, cut one after another."></picture>

Open to summer 2027 internships in Bangkok or Samut Prakan.<br>
[narinthon.fw@gmail.com](mailto:narinthon.fw@gmail.com) · [LinkedIn](https://www.linkedin.com/in/narinthon-y/) · [npm](https://www.npmjs.com/~fournarin)

I'm Narinthon Yangngam, a second-year Computer Engineering and Digital Technology student at Chulalongkorn. I build tools for people who run operations: factory engineers, shift leads, analysts. I test them the way they'd get tested at work.

**How I work**

- **Answers show where they came from.** Neo Chat and tamra cite the manual page or the clause. When nothing in the documents fits, they say "not found" instead of guessing.
- **Numbers come from a test set, not a demo.** 93 graded questions for Neo Chat, 7,800 simulated shifts before the maintenance planner shipped, a must-abstain set for tamra.
- **It ends with the people who use it.** Neo Chat runs on a Jetson inside a CPF factory and was handed over with runbooks and Thai sign-off forms.

## Work

**Neo Chat** · CPF Group · May to Jul 2026 · sole engineer<br>
On-premise RAG for factory engineers who ask in Thai or English about English-only manuals and scanned wiring drawings. Hybrid retrieval (bge-m3 + PostgreSQL full-text, RRF, cross-encoder) and an NLI gate that says "not found" instead of guessing, all on one NVIDIA Jetson AGX Orin. Answer coverage went from 63% to 80% on a 93-question test set and reranking from 5.7 s to 1.6 s. In production now. The code belongs to CPF, so it isn't here.

## Projects

<a href="https://github.com/fournarin/sortdesk"><img src="assets/v7/sortdesk.jpg" width="100%" alt="SortDesk: know which trucks won't make it, and who to move. A phone with the real LINE chat, showing one truck at risk, in front of the live desk with its 3D view of the sort center and the truck board. For a simulated parcel sort center: 89.0% of parcels leave on time with its plan, 86.3% without. 162 of 202 late causes named right. 37 of 39 AI answers right in all 3 trials."></a>

**[sortdesk](https://github.com/fournarin/sortdesk)** · [live demo](https://sortdesk.onrender.com)<br>
An operations desk for the shift lead of a simulated parcel sort center. It names the trucks that will leave parcels behind up to three hours ahead, says why, and plans who to move. Ask it in Thai or English on the page or in a LINE chat that also sends alerts, and the next lead gets a one-page handover. Graded by script against a hidden answer key: 37 of 39 assistant questions right in all 3 trials, all 10 prompt injections refused. All data is synthetic.

<a href="https://github.com/fournarin/bkk-cctv-dsde"><img src="assets/v7/bkk.jpg" width="100%" alt="Bangkok, 99 cameras: when is this road quiet, and how sure? A phone with one camera's page, its picture and a week of hours, in front of the 3D map of Bangkok at 17:40. 67 of 99 places are busy at 17:40. 55 of 99 have the same busier rush on all 4 weekdays checked. The model is off by 2.5 vehicles a picture on average."></a>

**[Bangkok, 99 cameras](https://github.com/fournarin/bkk-cctv-dsde)** · [live map](https://bangkok-99-cameras.pages.dev/?lang=en)<br>
A 3D map of one week of Bangkok traffic, in Thai and English, counted from 60,000 camera pictures. Pick a place to see when it is busy or quiet, compare two hours side by side, or draw your route. Each camera's page also says how far off the model tends to be. The site is my own version. The counts come from a [six-person course project](https://github.com/E3-Embed/bkk-cctv-dsde) I led, where I did the scraping and the integration.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/fournarin/predictive-maintenance-dispatch"><img src="assets/v5/pdm.jpg" width="100%" alt="predictive-maintenance-dispatch cover: the shift lead's work-order board and the technician's phone showing a lockout step. Forecast error 5.4 min against 13.5 for a baseline. 7,800 simulated shifts, 1,763 tests, 141 decision records."></a><br>
<b><a href="https://github.com/fournarin/predictive-maintenance-dispatch">predictive-maintenance-dispatch</a></b> · individual study<br>
Forecasts when a machine crosses its alarm line, writes the work order only from engineer-approved steps, then a CP-SAT planner assigns it. Over 7,800 simulated shifts the planner wasn't worth it at full staffing and was when short-handed.</td>
<td width="50%" valign="top"><a href="https://github.com/fournarin/tamra"><img src="assets/v5/tamra.jpg" width="100%" alt="tamra cover: a real answer citing clause 13 of a university regulation, and a real refusal for a tom yum recipe where the best cosine was 0.142 and the model was not called. 76.3% answer accuracy, 91.4% citations correct, 92.5% must-abstain refused."></a><br>
<b><a href="https://github.com/fournarin/tamra">tamra</a></b> · v1.0<br>
Cited Q&amp;A on Thai university regulations with a small local model. If no passage clears the relevance floor, the model is never called.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/fournarin/ctx-burn"><img src="assets/v5/ctx.jpg" width="100%" alt="ctx-burn cover: real terminal output of npx ctx-burn showing a turn-0 tax of 35,877 tokens, 17.9% of a 200k window, mostly from MCP servers."></a><br>
<b><a href="https://github.com/fournarin/ctx-burn">ctx-burn</a></b> · on npm<br>
<code>npx ctx-burn</code> counts the tokens your coding agent loads before you type: rule files and MCP servers. A GitHub Action fails CI when that grows.</td>
<td width="50%" valign="top"><a href="https://github.com/fournarin/claymation"><img src="assets/v5/clay.jpg" width="100%" alt="claymation cover: four clay scenes, a breakfast table, a frog on a lily pond, a hot-air balloon by a floating island and the word HELLO in clay letters, each with the one-line prompt that made it."></a><br>
<b><a href="https://github.com/fournarin/claymation">claymation</a></b> · 40+ stars, on npm<br>
An agent skill that turns one sentence into a clay stop-motion scene, page or small game in three.js.</td>
</tr>
<tr>
<td colspan="2" valign="top"><b>Also</b><br><br>
<b><a href="https://github.com/fournarin/n8n-honest-rag">n8n-honest-rag</a></b> · an n8n RAG template that answers "I don't know" when the documents don't cover it.<br><br>
<b><a href="https://github.com/E3-Embed/SmartDeskLight">SmartDeskLight</a></b> · ESP32 desk lamp with closed-loop lux control. I wrote the FreeRTOS gateway firmware and its MQTTS link to a self-hosted EMQX broker.<br><br>
<b>Awards</b> · Top 25, AI Thailand Hackathon 2024 (NECTEC) · Thailand representative, Thailand-Japan ICT Fair 2024</td>
</tr>
</table>

**Tools I use most** · Python · SQL · dbt · PostgreSQL · pandas · LangGraph · pgvector · Qdrant · YOLO · OR-Tools CP-SAT · FastAPI · Next.js · TypeScript · n8n · Apps Script · Docker · GitHub Actions · Jetson / CUDA
