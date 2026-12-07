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

## Featured projects

<div align="center">

<a href="https://github.com/samir-aitabbou/claims-vision-azure"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/repo-claims-vision-azure-dark.svg"><img src="./assets/generated/repo-claims-vision-azure.svg" alt="claims-vision-azure" width="420"/></picture></a> <a href="https://github.com/samir-aitabbou/realtime-voice-agent-azure"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/repo-realtime-voice-agent-azure-dark.svg"><img src="./assets/generated/repo-realtime-voice-agent-azure.svg" alt="realtime-voice-agent-azure" width="420"/></picture></a>
<br/>
<a href="https://github.com/samir-aitabbou/multilingual-messenger-azure"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/repo-multilingual-messenger-azure-dark.svg"><img src="./assets/generated/repo-multilingual-messenger-azure.svg" alt="multilingual-messenger-azure" width="420"/></picture></a> <a href="https://github.com/samir-aitabbou/Multi-Agent-Customer-Support-on-Azure-AI-Foundry"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/repo-Multi-Agent-Customer-Support-on-Azure-AI-Foundry-dark.svg"><img src="./assets/generated/repo-Multi-Agent-Customer-Support-on-Azure-AI-Foundry.svg" alt="Multi-Agent-Customer-Support-on-Azure-AI-Foundry" width="420"/></picture></a>
<br/>
<a href="https://github.com/samir-aitabbou/code-mode-bench"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/repo-code-mode-bench-dark.svg"><img src="./assets/generated/repo-code-mode-bench.svg" alt="code-mode-bench" width="420"/></picture></a>

</div>

<br/>

| Project | What it does | Stack |
| :-- | :-- | :-- |
| **[claims-vision-azure](https://github.com/samir-aitabbou/claims-vision-azure)** | Motor-insurance claim pre-assessment: the claim form and repair invoice are read by Document Intelligence, damage photos by a custom Content Understanding analyzer, then explainable rules and GPT-4.1-mini vision cross-check everything; claims are indexed in Azure AI Search with facets and OData filters. A deliberately fraudulent claim is flagged for review. [Watch the demo](https://github.com/samir-aitabbou/claims-vision-azure/blob/main/docs/media/claims-vision-demo.mp4). | Document Intelligence · Content Understanding · Azure OpenAI · AI Search · Entra ID · FastAPI |
| **[code-mode-bench](https://github.com/samir-aitabbou/code-mode-bench)** | Controlled benchmark of Code Mode vs classic MCP tool calling on a single 24 GB GPU: 300 trials, automatic SQL grading, raw results and traces. [Read the write-up](https://samiraitabbou.hashnode.dev/i-benchmarked-code-mode-vs-classic-mcp-on-a-single-24-gb-gpu). | Python · vLLM · MCP · Docker |
| **[multilingual-messenger-azure](https://github.com/samir-aitabbou/multilingual-messenger-azure)** | Chat where everyone writes or speaks in their own language and reads or hears every message in theirs: text translated once per room language, voice notes transcribed and translated in one Speech session, neural voices on demand. [Watch the demo](https://github.com/samir-aitabbou/multilingual-messenger-azure/blob/main/docs/media/messenger-demo.mp4). | Azure Translator · Azure Speech · Entra ID · FastAPI |
| **[realtime-voice-agent-azure](https://github.com/samir-aitabbou/realtime-voice-agent-azure)** | Real-time speech-to-speech voice agent: a Microsoft Foundry agent answers out loud over one WebSocket, handles barge-in and semantic end-of-turn detection. FastAPI relay with keyless Entra ID auth, web console with a live protocol-event inspector, agent and voice config defined as code. [Watch the demo](https://github.com/samir-aitabbou/realtime-voice-agent-azure/blob/main/docs/media/voice-agent-demo.mp4). | Azure Speech Voice Live · Foundry Agent Service · Entra ID · FastAPI · WebSocket |
| **[Multi-Agent-Customer-Support-on-Azure-AI-Foundry](https://github.com/samir-aitabbou/Multi-Agent-Customer-Support-on-Azure-AI-Foundry)** | Multi-agent customer support on Microsoft Foundry: triage, specialist agents grounded on docs and live business tools, QA review and human approval for refunds. Evaluated with a labelled dataset and an LLM judge; CI on GitHub Actions. | Azure AI Foundry · Agent Framework · MCP · FastAPI |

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
| **Laneva Boats** · maritime | 3 specialized agents for ES-TRIN compliance reports; RAGAS benchmark of 6 embedding models | **3–5 days → 30 min** · MRR 0.950 · Recall@5 96.7% |
| **D3E** · engineering | On-premise document platform: multimodal extraction (Docling, vision model), OCR, RAG assistant | **3 models orchestrated on one GPU** |
| **D3E** · engineering | Local LLM connected to an ERP through function calling, SQL guardrails | **1,200+ tables** queried in natural language |
| **Candide Blue** · water | Filtration recommendation pipeline, geospatial address-to-network matching (GeoPandas, PostGIS) | **24 M analyses** · 98.7% coverage |
| **Greencityzen** · IoT | Conv1D autoencoder for anomaly detection, served as a microservice (PyTorch, MLflow, FastAPI) | Retrainable model in production |
| **Now4Women** · healthcare | Multi-agent platform (LangChain, OpenAI Agents SDK), serverless on AWS with Terraform | From scoping to production |

## Stack

<div align="center">
<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,sklearn,fastapi,docker,terraform,azure,aws,gcp,postgres,kafka,linux&perline=14&theme=dark" alt="Tech stack"/>
</div>

<br/>

**ML & DL** PyTorch · TensorFlow · scikit-learn · computer vision · anomaly detection<br/>
**NLP & Speech** Transformers · Hugging Face · Docling · OCR · Whisper · pyannote · Azure AI Speech (Voice Live, STT/TTS) · Azure AI Language<br/>
**LLMs & GenAI** vLLM · Ollama · RAG · Qdrant · FAISS · VLM · fine-tuning<br/>
**Azure AI** Microsoft Foundry · Azure OpenAI · AI Search · Document Intelligence · Content Understanding · AI Speech · Translator · Content Safety<br/>
**AI Agents** Azure AI Foundry · Microsoft Agent Framework · OpenAI Agents SDK · LangChain · LangGraph · MCP · guardrails<br/>
**Evaluation & MLOps** RAGAS · Langfuse · MLflow · Docker · CI/CD · Terraform<br/>
**Data** SQL · Pandas · GeoPandas · PostgreSQL/PostGIS · Spark · Kafka · Airflow · BigQuery

## GitHub in numbers

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/overview-dark.svg"><img src="./assets/generated/overview.svg" alt="GitHub overview" width="860"/></picture>
<br/><br/>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/activity-dark.svg"><img src="./assets/generated/activity.svg" alt="Contribution activity, last 52 weeks" width="860"/></picture>
<br/><br/>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/languages-dark.svg"><img src="./assets/generated/languages.svg" alt="Top languages across all repositories" width="860"/></picture>

<sub>Generated daily by GitHub Actions from the GitHub API · private repositories are included in the counts, never named</sub>

</div>

## Background

**Experience** AI Consultant, MOVE2DIGITAL (2024–now) · Data Scientist intern, Alteca (2024) · Big Data Engineer intern, UM6P (2023) · Data Science internships, MediaCaris and 3D Smart Factory (2022)<br/>
**Education** MSc Computer Science, Artificial Intelligence, Avignon Université (2024) · Engineering degree, Software and Intelligent Systems, FST Tanger (2023)<br/>
**Certifications** Microsoft AI-103 Azure AI Apps and Agents Developer (in preparation, [hands-on labs](https://github.com/samir-aitabbou/azure-ai-103-labs)) · Hugging Face: Supervised Fine-tuning, AI Agents Fundamentals, Fundamentals of MCP, MCP Automation in Production · InnovatiCS: Data Science and AI

<br/>

> *"[…] une vraie maîtrise des architectures IA locales, mais surtout une capacité à les intégrer intelligemment dans un système d'information existant."*
> **Benjamin Navarrete**, Group IT Manager, D3E · client

> *"Samir was reliable, structured, and clear in his approach, and delivered exactly what we needed at that early stage."*
> **Natalia Gaydukova**, Founder & CEO, NOW For Women · client

<br/>

<div align="center">
<sub>Working on an ML, LLM or AI agent project? <a href="mailto:samir.1.aitabbou@gmail.com">Email me</a> or connect on <a href="https://www.linkedin.com/in/samir-ait-abbou-b5090a1bb/">LinkedIn</a>.</sub>
</div>
