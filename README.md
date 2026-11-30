<div align="center">

# Awesome Craft Hyperloop [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.

<img src="assets/craft-hyperloop.svg" alt="Pixel-art evening workshop with a generic test-tube section, a small pod silhouette inside the bore, and a control panel, labelled CRAFT HYPERLOOP" width="100%">

![Tools](https://img.shields.io/badge/tools-11-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-4-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-67-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Hyperloop?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Hyperloop?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop/commits/main)

</div>

This list covers open-source software from student hyperloop teams: pod control code, ground-station and telemetry interfaces, shared firmware libraries, and a short set of electromagnetic design tools. The concept was published in August 2013 as the SpaceX Hyperloop Alpha paper; an archived copy is at [this 2013 snapshot](https://web.archive.org/web/20131004222552/http://www.spacex.com/sites/spacex/files/hyperloop_alpha.pdf). That paper is a design document, not software, so it is not a list entry. The University of Edinburgh team also publishes earlier year-specific repositories under the [Hyp-ed](https://github.com/Hyp-ed) organisation; this list includes the current 2027 tree. The SpaceX Hyperloop Pod Competition ran from 2015 to 2019. The Boring Company describes it as student and hobbyist competitions held over those years, and archived SpaceX competition pages and contemporary reporting place the fourth event in July 2019. Bloomberg, Reuters and the BBC reported in December 2023 that Hyperloop One was shutting down, with remaining staff finishing at the end of that year; Engadget reported a staff confirmation of that Bloomberg account. This list does not treat a commercial passenger hyperloop as a completed system. Vendor or project claims about operational routes, passenger service or top speeds should be read as <span class="ev-goal">GOAL</span> unless a named source is given. TUM Hyperloop's public GitHub organisation in this snapshot contained only a stale demonstrator frontend and related files, not pod-control software, so those repositories are not listed. Some otherwise useful student repositories are listed even though they have no licence file; that is flagged in the entry. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [Student pod software](#student-pod-software)
- [Control stations and GUIs](#control-stations-and-guis)
- [Firmware libraries and protocols](#firmware-libraries-and-protocols)
- [Simulation and electromagnetic design](#simulation-and-electromagnetic-design)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">11</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">67</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">15</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">4/11</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">67</span>) and combined forks (<span class="ev-est">15</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (11 of 11 entries for stars, 11 of 11 for forks).
- Pushed in the last 30 days (<span class="ev-est">4/11</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Helios III</b></td><td>Student pod software</td><td align="right"><span class="ev-fact">12</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Hyperloop UPV Control Station</b></td><td>Control stations and GUIs</td><td align="right"><span class="ev-fact">11</span></td><td><code>██████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>ST-LIB</b></td><td>Firmware libraries and protocols</td><td align="right"><span class="ev-fact">11</span></td><td><code>██████████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Serpenta</b></td><td>Control stations and GUIs</td><td align="right"><span class="ev-fact">10</span></td><td><code>█████████████████</code></td></tr>
<tr><td align="center">5</td><td><b>Swissloop Control Panel</b></td><td>Control stations and GUIs</td><td align="right"><span class="ev-fact">9</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">6</td><td><b>Theia</b></td><td>Student pod software</td><td align="right"><span class="ev-fact">4</span></td><td><code>███████</code></td></tr>
<tr><td align="center">7</td><td><b>HYPED 2027</b></td><td>Student pod software</td><td align="right"><span class="ev-fact">3</span></td><td><code>█████</code></td></tr>
<tr><td align="center">8</td><td><b>ADJ</b></td><td>Firmware libraries and protocols</td><td align="right"><span class="ev-fact">3</span></td><td><code>█████</code></td></tr>
<tr><td align="center">9</td><td><b>UTHT EM-FEA</b></td><td>Simulation and electromagnetic design</td><td align="right"><span class="ev-fact">2</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>Hypervisor</b></td><td>Control stations and GUIs</td><td align="right"><span class="ev-fact">1</span></td><td><code>██</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Student pod software" : 19
    "Control stations and GUIs" : 31
    "Firmware libraries and protocols" : 15
    "Simulation and electromagnetic design" : 2
```

### Licences

![None](https://img.shields.io/badge/None-5-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-3-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-2-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Many student repositories have no licence file, which is flagged in the entry text. Stale projects are also flagged.

## Student pod software

Open control software from student teams. Delft Hyperloop published control code for Helios III and Theia; neither repository had a licence file in this snapshot, and both are stale by the twelve-month rule used in this series.

- [Helios III](https://github.com/delft-hyperloop/Helios_III) - Control code for Delft Hyperloop 08's Helios III pod, including the main application and a ground-station frontend and backend. No licence file was present at the repository HEAD on 2026-11-22. The last push in this snapshot was 2024-11-26. Stale: last push 2024-11-26, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/delft-hyperloop/Helios_III?style=flat-square&label=%E2%AD%90)
- [HYPED 2027](https://github.com/Hyp-ed/hyped-2027) - Pod-side and telemetry code for the University of Edinburgh Hyperloop Team's 2027 pod, with Rust/Embassy firmware on STM32 microcontrollers and a TypeScript base station. ![Stars](https://img.shields.io/github/stars/Hyp-ed/hyped-2027?style=flat-square&label=%E2%AD%90)
- [Theia](https://github.com/delft-hyperloop/DH09-sw) - Control code and ground station for Delft Hyperloop 09's Theia pod. The README presents the repository as the brains of the pod and says the team made the code base open source. No licence file was present at the repository HEAD on 2026-11-22. The last push in this snapshot was 2025-07-24. Stale: last push 2025-07-24, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/delft-hyperloop/DH09-sw?style=flat-square&label=%E2%AD%90)

## Control stations and GUIs

Ground-station, telemetry and operator interfaces used to run and watch a pod or a public demo.

- [Hyperloop UPV Control Station](https://github.com/Hyperloop-UPV/software) - Hyperloop UPV's Control Station and Ethernet View monorepo for the H11 season, used to receive and send data from and to a hyperloop prototype. ![Stars](https://img.shields.io/github/stars/Hyperloop-UPV/software?style=flat-square&label=%E2%AD%90)
- [Hypervisor](https://github.com/Hyperloop-UPV/Hypervisor) - Full-stack real-time telemetry platform for public Hyperloop demos, capturing live packet data and visualising system state via SSE streaming. ![Stars](https://img.shields.io/github/stars/Hyperloop-UPV/Hypervisor?style=flat-square&label=%E2%AD%90)
- [Serpenta](https://github.com/delft-hyperloop/serpenta) - GUI standard created by Delft Hyperloop 08, published as a long-term open-source product for building mission-critical GUIs. The last push in this snapshot was 2025-09-11. Stale: last push 2025-09-11, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/delft-hyperloop/serpenta?style=flat-square&label=%E2%AD%90)
- [Swissloop Control Panel](https://github.com/swissloop/ControlPanel) - Control and visualisation software for the telemetry data of Swissloop prototypes, implemented as an Electron application. The README says the most recent version was developed during the 2021/2022 season. The last push in this snapshot was 2022-12-05. Stale: last push 2023-01-23, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/swissloop/ControlPanel?style=flat-square&label=%E2%AD%90)

## Firmware libraries and protocols

Shared board libraries, packet schemas and board firmware from Hyperloop UPV. ST-LIB and ADJ had no licence file in this snapshot.

- [ADJ](https://github.com/Hyperloop-UPV/adj) - Configuration format used by the Hyperloop UPV Control Station, a collection of JSON files that define boards, measurements, packets and general system information. No licence file was present at the repository HEAD on 2026-11-22. ![Stars](https://img.shields.io/github/stars/Hyperloop-UPV/adj?style=flat-square&label=%E2%AD%90)
- [LCU Slave](https://github.com/Hyperloop-UPV/LCU-Slave-H11) - STM32 firmware for a Hyperloop UPV LCU Slave board, based on the team's CMake and VS Code firmware template and the ST-LIB library. ![Stars](https://img.shields.io/github/stars/Hyperloop-UPV/LCU-Slave-H11?style=flat-square&label=%E2%AD%90)
- [ST-LIB](https://github.com/Hyperloop-UPV/ST-LIB) - C++ library to simplify STM32 H7 firmware development, organised into HALAL, ST-LIB_LOW and ST-LIB_HIGH layers. No licence file was present at the repository HEAD on 2026-11-22. ![Stars](https://img.shields.io/github/stars/Hyperloop-UPV/ST-LIB?style=flat-square&label=%E2%AD%90)

## Simulation and electromagnetic design

Open simulation and finite-element work for linear induction motors and related levitation hardware. Ready-made, actively maintained hyperloop system models are rare.

- [UTHT EM-FEA](https://github.com/UTHT/EM-FEA) - Electromagnetic finite-element analysis for hyperloop propulsion and levitation, including MATLAB/FEMM and MagNet simulations of double-sided and transverse-flux linear induction motors. No licence file was found in the repository. Last push 2021-11-19. Stale: last push 2021-11-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/UTHT/EM-FEA?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software. This list does not claim that unidentified sightings are extraterrestrial.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Hyperloop&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Hyperloop&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
