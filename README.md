<div align="center">

<img src="./profile/banner.svg" alt="Youssef Ammar: Automation Engineer, Test Automation & CI/CD, DevOps" width="100%"/>

# 👋 Hi, I'm Youssef

**Automation Engineer · Test Automation & HiL · CI/CD · on my way to DevOps & Cloud**

I build pipelines that test things automatically, keep test infrastructure running, and automate whatever I have to do twice.

[![Website](https://img.shields.io/badge/-youssefammar.dev-0b0a09?style=for-the-badge&logo=googlechrome&logoColor=c2a06b)](https://youssefammar.dev)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0b0a09?style=for-the-badge&logo=linkedin&logoColor=c2a06b)](https://www.linkedin.com/in/youssefammardev)

**Jump to:** [🧭 At a glance](#-at-a-glance) · [🛠️ Toolbox](#%EF%B8%8F-toolbox) · [🚧 Building now](#-building-now) · [📦 Projects](#-projects)

</div>

## 🧭 At a glance

| | |
|---|---|
| **Day job** | Test & Development Engineer in automotive software. I build and run **Zuul CI pipelines** for pull-request quality gates, orchestrate automated tests through REST APIs, and keep the **HiL test infrastructure** stable. |
| **Background** | M.Sc. Automation Engineering (RWTH Aachen), B.Eng. Electrical Engineering (FH Aachen). Theses on Software-in-the-Loop control and Hardware-in-the-Loop simulation. |
| **Where I'm heading** | DevOps, platform and cloud engineering: infrastructure as code, Kubernetes, GitOps and observability. This profile is where I learn it in public. |
| **How I work** | Test first, automate second, document always. If it isn't in a pipeline, it doesn't exist. |
| **Based in** | Bavaria, Germany 🇩🇪 · German, Arabic, French, English |

## 🛠️ Toolbox

**Daily**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Zuul CI](https://img.shields.io/badge/Zuul_CI-334155?style=flat-square&logo=zuul&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat-square&logo=ansible&logoColor=white)

**Cloud & observability**

![AWS](https://img.shields.io/badge/AWS_EC2-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Sentry](https://img.shields.io/badge/Sentry-362D59?style=flat-square&logo=sentry&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white)

**Learning right now**

![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Argo CD](https://img.shields.io/badge/Argo_CD-EF7B4D?style=flat-square&logo=argo&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white)

**Automation & test systems**

HiL / SiL · ECU-TEST · test.guide · CODESYS · TwinCAT · Vector tools · REST APIs

## 🚧 Building now

Every project goes through the same pipeline before it gets a ✅ here:

```mermaid
flowchart LR
    pr["Pull request"] --> lint["Lint &<br/>type check"] --> test["Tests"] --> sec["Security scan<br/>(deps, image, IaC)"] --> build["Build &<br/>push image"] --> deploy["Deploy"]
    deploy --> obs["Metrics &<br/>alerts"]
```

| Status | Project | What it is |
|---|---|---|
| 🚧 | **ci-toolkit** | Reusable, hardened GitHub Actions workflows for Python and Docker projects. Every other repo here uses them. |
| 📋 | **cloud-lab** | AWS infrastructure as code with Terraform: remote state, OIDC instead of static keys, plan on PR, cost gate. |
| 📋 | **k8s-gitops-lab** | k3s + Argo CD + Helm + Prometheus/Grafana, everything declared in Git. |
| 📋 | **flaky-hunter** | Finds flaky tests from JUnit results across CI runs and reports them. |

<sub>🚧 in progress · 📋 planned · ✅ done. Planned projects link here as soon as there is code to look at.</sub>

## 📦 Projects

<!-- Fill in once the first repos have code, CI and a README. Pin the same repos on the profile.
| Project | What it does |
|---|---|
| **[ci-toolkit](https://github.com/youssefammardev/ci-toolkit)** | ... |
-->

*Coming as each one passes its own pipeline.*

---

<div align="center">
<sub>Open to junior DevOps / CI/CD roles and test automation roles in Bavaria, Switzerland and Austria. Say hi on <a href="https://www.linkedin.com/in/youssefammardev">LinkedIn</a>.</sub>
</div>
