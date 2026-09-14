---
title: Introduction to DevOps
date: Wednesday 9th September 2026 10:02:00
modified_date: Wednesday 9th September 2026 10:02:00
summary: A slight introduction to DevOps, fundamental concepts, and tools that all DevOps Engineers adopt in production environments.
aliases: dOps
uuid: f2098425-5841-4d05-ada1-2b6497263974
tags:
    - index
    - cindor
    - cindor-docs
    - devops
    - devops-roadmap
index_depth: 0
hidden: false
is_index?: true
hide:
    - navigation
    - toc
---

# Introduction to Devops

## Summary

This page serves as the main index file for DevOps. DevOps is a process that
combine development and operations to deliver software that has been built,
tested, and deployed reliably. Alongside this, DevOps has 4 key principles (or
known as pillars) that guide its practice. These 4 pillars are the following:

- Culture;
- Lean Product;
- Architecture;
- Technology.

DevOps also has a set of functions, or capabilities, which include various practices
within each function or across functions:

- Continous Planning;
- Continous Integration;
- Continous Delivery;
- Continous Operations;
- Continous Quality;
- Continous Security;
- Continous Collaboration;
- Continous Improvement.

## Purpose & Scope

For this entire folder `/devops`, we will be looking into the DevOps process, from
why it exists in the first place, to its principles and practices that govern how
we shape and deliver software for users. The scope of this folder includes but is
not limited to the following:

- **DevOps**: This includes the principles, practices, and functions that define the DevOps process.
- **CI/CD**: This is a continuation of the DevOps process, focusing more on the tools and practices that support continuous integration and continuous deployment.
- **Tools/Software**: This includes software like Ansible, Terraform, Jenkins, and more.
- **Infrastructure as Code (IaC)**: This includes tools like Terraform and Ansible that allow you to define and manage infrastructure as code.
- **Container Orchestration**: This includes tools like Kubernetes, Docker, Helm, and Podman that allow you to manage and deploy containers.
- **Cloud Computing**: This includes a short introduction to cloud computing concepts, which goes over Digital Ocean, AWS, and Azure. Most concepts will be covered further in the folder `/system-design`.
- **Monitoring and Observability**: This includes tools like Graphana, Prometheus,
  and important concepts like logging, tracing, and metrics that should be monitored
  and observed effectively.
    - This is more of an extension to DevOps, but it's a highly sought out skillset.

## Folder Structure

The `/devops` folder is organized into sub-folders that go over each tool or concept in depth, along with some folders going deeper into specific tools. Here is a high level overview of the folder structure:

```bash
devops/
├── index.md                    # You are here!
├── changelog.md                # Changelog index file for all topics
├── basics/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
├── linux/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
├── tools/
│   └── <topic>/
│       ├── index.md            # Topic overview/details, root
│       └── changelogs/
│           └── YYYY-MM-DD-changelog-<shortform>.md
└── */...
```

Things that I need to take note of:

- Ansible
- Docker
- Jenkins CI/CD
- Github Actions CI/CD
- Kubernetes
- Terraform, Pulumi, OpenTofu
- OpenShift
- AWS
- Azure

I know there is a roadmap that I can use to learn DevOps, however the roadmap
encourages you to learn a programming language first before moving onto the basics
of DevOps.

I know python somewhat, and I am learning go. These 2 languages should be more than
enough to get started with DevOps. After this we would need to learn Bash scripting.
Then understand the terminal moving along with Vim or Nano.

I know Git, I know somewhat of Docker (docker compose yes, creating your own docker
images no) and after this I would need to go into learning Networking before working
towards learning Cloud Providers which include AWS or Azure.

The flow is mapped out as follows:

```bash
Learn a Programming Language -> Python or Go
|
Learn Bash Scripting
|
Learn Terminal w/Vim or Nano
|
Learn Git (Already know this quite well)
|
Learn Networking -> FTP/SFTP, DNS, HTTP, HTTPS, SSL, TLS, SSH, OSI Model, etc
|
Learn Cloud Providers -> AWS, Azure
|
Learn Config Management -> Ansible
|
Learn Provisioning -> Terraform, Pulumi, OpenTofu
|
Learn CI/CD Tools -> Jenkins, GitHub Actions
|
Learn Logs Management -> Loki, ELK, Splunk
|
Learn Infra Monitoring -> Grafana, Prometheus, DataDog
|
Learn Secrets Management -> HashiCorp Vault, SOPs
|
Learn Container Orchestration -> Docker Swarm, GKE/EKS/AKS, Kubernetes, OpenShift
|
Learn Artifact Management -> Docker Registry, Helm, Artifactory
|
Learn GitOps -> ArgoCD
|
Learn Service Mesh -> Istio, Consul
|
Learn Cloud Design Patterns -> Availability, Data Management, Design and Implementation, Management and Monitoring
```

## Recommended Sub-Topics/Sections

!!! info

    We recommend looking at the foundational notes first, before moving on to the
    more complex topics that are often just deep dives of each respective tool for
    DevOps!

While you are free to explore sections of the folder `/devops`, here are a few picked
notes and documents that provide a good introduction to getting started:

- [Foundational Note](<>): This note covers X and Y.
- [Foundational Note](<>): This note covers X and Y.
- [Foundational Note](<>): This note covers X and Y.
