<div align="center">

<img src="./assets/banner.png" width="100%" alt="Samir Ait-Abbou, AI & ML Engineer"/>

# Samir Ait-Abbou

**AI & ML Engineer** · Machine Learning · NLP · LLMs · AI Agents · MCP
<br/>
<sub>Marseille, France · AI Consultant at MOVE2DIGITAL (European Digital Innovation Hub)</sub>

<br/><br/>

<a href="https://www.linkedin.com/in/samir-ait-abbou-b5090a1bb/"><img src="https://img.shields.io/badge/LinkedIn-0F6E6E?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="https://samiraitabbou.hashnode.dev"><img src="https://img.shields.io/badge/Blog-0F6E6E?style=flat-square&logo=hashnode&logoColor=white" alt="Blog"/></a>
<a href="https://portfolio-liart-seven-83.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-0F6E6E?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio"/></a>
<a href="mailto:samir.1.aitabbou@gmail.com"><img src="https://img.shields.io/badge/Email-0F6E6E?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>

</div>

<br/>

I design and ship AI systems to production, from classic machine learning to LLMs and agents, in the cloud (Azure, AWS, GCP) or fully on-premise on self-hosted GPUs. I choose the right tool for each problem (ML model, deterministic rules or LLM), and I measure what I ship.

<br/>

<div align="center">

| **10×** | **3–5 days → 30 min** | **1,200+** | **24 M** | **300** |
| :--: | :--: | :--: | :--: | :--: |
| faster than real time<br/><sub>self-hosted medical transcription</sub> | compliance reports<br/><sub>3 specialized agents</sub> | ERP tables<br/><sub>queried in natural language</sub> | water-quality analyses<br/><sub>geospatial data pipeline</sub> | agent trials<br/><sub>open MCP benchmark</sub> |

</div>

<br/>

## Featured

<div align="center">
<a href="https://github.com/samir-aitabbou/code-mode-bench"><img src="https://github-readme-stats.vercel.app/api/pin/?username=samir-aitabbou&repo=code-mode-bench&theme=transparent&hide_border=true&title_color=0F6E6E&icon_color=0F6E6E" alt="code-mode-bench"/></a>
<a href="https://github.com/samir-aitabbou/realtime-voice-agent-azure"><img src="https://github-readme-stats.vercel.app/api/pin/?username=samir-aitabbou&repo=realtime-voice-agent-azure&theme=transparent&hide_border=true&title_color=0F6E6E&icon_color=0F6E6E" alt="realtime-voice-agent-azure"/></a>
<a href="https://github.com/samir-aitabbou/contosopay-support-platform"><img src="https://github-readme-stats.vercel.app/api/pin/?username=samir-aitabbou&repo=contosopay-support-platform&theme=transparent&hide_border=true&title_color=0F6E6E&icon_color=0F6E6E" alt="contosopay-support-platform"/></a>

</div>

<br/>

| Project | What it does | Stack |
| :-- | :-- | :-- |
| **[code-mode-bench](https://github.com/samir-aitabbou/code-mode-bench)** | Controlled benchmark of Code Mode vs classic MCP tool calling on a single 24 GB GPU: 300 trials, automatic SQL grading, raw results and traces. [Read the write-up](https://samiraitabbou.hashnode.dev/i-benchmarked-code-mode-vs-classic-mcp-on-a-single-24-gb-gpu). | Python · vLLM · MCP · Docker |
| **[realtime-voice-agent-azure](https://github.com/samir-aitabbou/realtime-voice-agent-azure)** | Real-time speech-to-speech voice agent: a Microsoft Foundry agent answers out loud over one WebSocket, handles barge-in and semantic end-of-turn detection. FastAPI relay with keyless Entra ID auth, web console with a live protocol-event inspector, agent and voice config defined as code. [Watch the demo](https://github.com/samir-aitabbou/realtime-voice-agent-azure/blob/main/docs/media/voice-agent-demo.mp4). | Azure Speech Voice Live · Foundry Agent Service · Entra ID · FastAPI · WebSocket |
| **[contosopay-support-platform](https://github.com/samir-aitabbou/contosopay-support-platform)** | Multi-agent customer support on Microsoft Foundry: triage, specialist agents grounded on docs and live business tools, QA review and human approval for refunds. Evaluated with a labelled dataset and an LLM judge; CI on GitHub Actions. | Azure AI Foundry · Agent Framework · MCP · FastAPI |

## Writing

- **[I Benchmarked Code Mode vs Classic MCP on a Single 24 GB GPU](https://samiraitabbou.hashnode.dev/i-benchmarked-code-mode-vs-classic-mcp-on-a-single-24-gb-gpu)** · 300 agent trials, two open models, six tasks
- **[MCP vs Code Mode: What Actually Changes, and When to Use Which](https://samiraitabbou.hashnode.dev/mcp-vs-code-mode)** · a guide built from the primary sources
- **[Cloud API or local infrastructure?](https://www.linkedin.com/feed/update/urn:li:activity:7434555048946388993/)** <sub>(FR)</sub> · cost study at 300 M tokens/month: ~$28,000 vs ~$3,300 in year one
- **[Choosing embedding models for RAG](https://www.linkedin.com/pulse/optimiser-le-choix-des-mod%C3%A8les-dembeddings-pour-les-rag-ait-abbou-gmhue/)** <sub>(FR)</sub> · benchmark method and selection criteria
- **[EU AI Act, Article 15](https://www.linkedin.com/feed/update/urn:li:activity:7480775219897524224/)** <sub>(FR)</sub> · accuracy, robustness and cybersecurity of high-risk AI systems

## Selected work

| Client | What I built | Result |
| :-- | :-- | :-- |
| **Rofim** · healthcare | Medical transcription pipeline migrated from AWS to fully self-hosted (Whisper, pyannote, Kyutai, vLLM) | Up to **10× faster than real time**, no third-party cloud |
| **Laneva Boats** · maritime | 3 specialized agents (Google ADK) for ES-TRIN compliance reports; RAGAS benchmark of 6 embedding models | **3–5 days → 30 min** · MRR 0.950 · Recall@5 96.7% |
| **D3E** · engineering | On-premise document platform: multimodal extraction (Docling, Qwen2.5-VL), OCR, RAG assistant | **3 models orchestrated on one GPU** |
| **D3E** · engineering | Local LLM connected to an ERP through function calling, SQL guardrails, Kubernetes inference | **1,200+ tables** queried in natural language |
| **Candide Blue** · water | Filtration recommendation pipeline, geospatial address-to-network matching (GeoPandas, PostGIS) | **24 M analyses** · 98.7% coverage |
| **Greencityzen** · IoT | Conv1D autoencoder for anomaly detection, served as a microservice (PyTorch, MLflow, FastAPI) | Retrainable model in production |
| **Now4Women** · healthcare | Multi-agent platform (LangChain, OpenAI Agents SDK), serverless on AWS with Terraform | From scoping to production |

## Stack

<div align="center">
<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,sklearn,fastapi,docker,kubernetes,terraform,azure,aws,gcp,postgres,kafka,linux&perline=14&theme=dark" alt="Tech stack"/>
</div>

<br/>

**ML & DL** PyTorch · TensorFlow · scikit-learn · computer vision · anomaly detection<br/>
**NLP & Speech** Transformers · Hugging Face · Docling · OCR · Whisper · pyannote · Azure AI Speech (Voice Live, STT/TTS) · Azure AI Language<br/>
**LLMs & GenAI** vLLM · Ollama · RAG · Qdrant · FAISS · Qwen2.5-VL · fine-tuning<br/>
**AI Agents** Azure AI Foundry · Microsoft Agent Framework · Google ADK · OpenAI Agents SDK · LangChain · LangGraph · MCP · guardrails<br/>
**Evaluation & MLOps** RAGAS · Langfuse · MLflow · Docker · Kubernetes · CI/CD · Terraform<br/>
**Data** SQL · Pandas · GeoPandas · PostgreSQL/PostGIS · Spark · Kafka · Airflow · BigQuery

## GitHub activity

<div align="center">
<img height="165" src="https://github-readme-stats.vercel.app/api?username=samir-aitabbou&show_icons=true&count_private=true&hide_rank=true&hide=prs,issues,contribs,stars&custom_title=GitHub%20stats&theme=transparent&hide_border=true&title_color=0F6E6E&icon_color=0F6E6E" alt="GitHub stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=samir-aitabbou&layout=compact&langs_count=6&theme=transparent&hide_border=true&title_color=0F6E6E" alt="Top languages"/>
<br/>
<img height="180" src="https://streak-stats.demolab.com/?user=samir-aitabbou&theme=transparent&hide_border=true&ring=0F6E6E&fire=0F6E6E&currStreakLabel=0F6E6E&sideNums=0F6E6E&sideLabels=808080&dates=808080" alt="Contribution streak"/>
<br/>
<img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=samir-aitabbou&custom_title=Activity&theme=minimal&hide_border=true&bg_color=00000000&color=808080&line=0F6E6E&point=0F6E6E&area=true&area_color=0F6E6E&title_color=0F6E6E" alt="Contribution activity graph"/>
</div>

## Background

**Experience** AI Consultant, MOVE2DIGITAL (2024–now) · Data Scientist intern, Alteca (2024) · Big Data Engineer intern, UM6P (2023) · Data Science internships, MediaCaris and 3D Smart Factory (2022)<br/>
**Education** MSc Computer Science, Artificial Intelligence, Avignon Université (2024) · Engineering degree, Software and Intelligent Systems, FST Tanger (2023)<br/>
**Certifications** Hugging Face: Supervised Fine-tuning, AI Agents Fundamentals, Fundamentals of MCP, MCP Automation in Production · InnovatiCS: Data Science and AI

<br/>

> *"[…] une vraie maîtrise des architectures IA locales, mais surtout une capacité à les intégrer intelligemment dans un système d'information existant."*
> **Benjamin Navarrete**, Group IT Manager, D3E · client

> *"Samir was reliable, structured, and clear in his approach, and delivered exactly what we needed at that early stage."*
> **Natalia Gaydukova**, Founder & CEO, NOW For Women · client

<br/>

<div align="center">
<sub>Working on an ML, LLM or AI agent project? <a href="mailto:samir.1.aitabbou@gmail.com">Email me</a> or connect on <a href="https://www.linkedin.com/in/samir-ait-abbou-b5090a1bb/">LinkedIn</a>.</sub>
</div>
