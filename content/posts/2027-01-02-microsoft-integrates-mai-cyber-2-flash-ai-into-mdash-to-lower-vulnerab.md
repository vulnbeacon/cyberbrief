---
title: "Microsoft Integrates MAI Cyber 2 Flash AI into MDASH to Lower Vulnerability Scanning Costs"
date: 2027-01-02
status: published
category: Vulnerabilities
summary: "Microsoft has introduced its new MAI Cyber 2 Flash artificial intelligence model to the MDASH software security scanner, offering preview customers a more affordable option for detecting vulnerabiliti"
image: "/thumbs/2027-01-02-microsoft-integrates-mai-cyber-2-flash-ai-into-mdash-to-lower-vulnerab.svg"
source: "https://cybersecuritynews.com/microsoft-mai-cyber-2-flash/"
---

Microsoft has introduced its new MAI Cyber 2 Flash artificial intelligence model to the MDASH software security scanner, offering preview customers a more affordable option for detecting vulnerabilities in code. Internal testing shows that while the cheaper model delivers substantial financial savings, it also results in a higher rate of missed security flaws compared to more expensive alternatives. The development highlights an ongoing industry trade-off between reducing defensive overhead and maintaining comprehensive detection coverage across complex software projects.

## What happened

The integration of MAI Cyber 2 Flash into MDASH builds on Microsoft's earlier implementation of AI-powered vulnerability scanning in Windows. According to an announcement, Microsoft evaluated the model to determine how much detection coverage security teams can retain when switching to a less expensive scanning option. 

Internal benchmarks measured recall—the percentage of known vulnerabilities correctly identified across complex software projects. MAI Cyber 2 Flash successfully identified 85.14% of known vulnerabilities during the test. For comparison, a competing model, GPT-6 Cyber, detected 90.70% of the known vulnerabilities, leaving a 5.56 percentage point gap. However, the cost efficiency of the newer model was significant: running the full test suite cost $4,517 in model charges using MAI Cyber 2 Flash, compared to $41,813 for GPT-6 Cyber. This puts the operating cost of the flash model at approximately 11% of the competing model's expense.

A separate promotional pricing structure lowers the estimated model charges for the same test down to $2,258, or roughly 5% of the GPT-6 Cyber cost. Eligible MDASH customers can receive a 50% discount on applicable MAI Cyber 2 Flash model charges through Microsoft Foundry until May 31, 2027. 

These figures only reflect model charges and do not account for the total cost of a complete security scan, nor do they cover the engineering hours required to investigate findings and test fixes. Manual triage can be extensive; a prior open-source security pilot conducted by Microsoft and GitHub involving an older MAI Cyber model generated thousands of potential issues. Following filtering and manual verification, security teams narrowed the results down to 99 verified reports submitted to six projects, such as Express and ImageMagick. This demonstrated that raw scanner output differs significantly from a curated list of confirmed vulnerabilities.

In addition to the MDASH integration, Microsoft plans to incorporate the model into Microsoft Perception, targeting the first quarter of 2027 to begin with its Web App Pen Test Agent. A preliminary 28-task evaluation using access to source code showed that GPT-5.5 alone verified exploitable weaknesses on 42.9% of tasks. When combining verified results from GPT-5.5 and MAI Cyber 2 Flash, the coverage increased to 53.6%. 

The push to reduce defensive expenditures arrives amid observations that attackers maintain low overhead when using AI. Microsoft Threat Intelligence estimated that a five-day campaign targeting 25 distinct hostnames belonging to financial institutions incurred roughly $30 in model charges. Separate CyberWarBench experiments also noted low model costs for simulated attacks, though differing attacker and defender tasks prevent a direct universal cost ratio.

## Technical details

The evaluations of MAI Cyber 2 Flash focused on vulnerability discovery metrics, specifically testing recall and exploit verification. 

- **Recall Testing:** Measured the share of known vulnerabilities a model correctly identified across complex software projects in internal MDASH evaluations. MAI Cyber 2 Flash achieved an 85.14% recall rate, while GPT-6 Cyber achieved 90.70%.
- **Exploit Verification:** Assessed whether a weakness could be actively exploited rather than simply identified. In a 28-task test using Microsoft Perception's Web App Pen Test Agent, GPT-5.5 alone verified exploitable weaknesses on 42.9% of tasks. Combining GPT-5.5 with MAI Cyber 2 Flash raised the verification coverage to 53.6%.
- **Operational Costs:** Running the full test suite incurred $4,517 in model fees for MAI Cyber 2 Flash, compared to $41,813 for GPT-6 Cyber. Promotional discounts available in Microsoft Foundry can further reduce model charges for the test suite to $2,258.

## Who is affected

MDASH preview customers utilizing the MAI profile in the Japan East, France Central, and West US regions are being automatically upgraded from MAI Cyber 1.1 to the new model. Microsoft intends to expand this rollout to additional regions. New customers can request access provided they maintain an active Azure subscription and obtain permission to create a Microsoft Foundry resource.

## Mitigation and what do to

Security teams evaluating cheaper AI scanning models must weigh the trade-off of reduced operational costs against a higher rate of missed vulnerabilities and the engineering labor required to review false positives. Useful metrics for organizations testing these models on their own repositories include tracking the number of confirmed findings, the time required to resolve them, and identifying which critical vulnerabilities the model fails to detect. 

New customers seeking to deploy the tooling can follow the Microsoft Foundry setup guide, which requires an active Azure subscription and appropriate resource creation permissions.

## Sources

- [Microsoft’s MAI Cyber 2 Flash AI Finds Software Vulnerabilities at One-Tenth the Cost](https://cybersecuritynews.com/microsoft-mai-cyber-2-flash/)
