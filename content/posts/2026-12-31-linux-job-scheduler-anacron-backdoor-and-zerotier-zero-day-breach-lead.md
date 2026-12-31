---
title: "Linux Job Scheduler Anacron Backdoor and ZeroTier Zero-Day Breach Lead Industry Security Roundups"
date: 2026-12-31
status: published
category: Vulnerabilities
summary: "A newly disclosed backdoor in the Debian Anacron package, tracked as CVE-2026-159651, allows local attackers to execute arbitrary payloads with root privileges. Concurrently, virtual networking provid"
image: "/thumbs/2026-12-31-linux-job-scheduler-anacron-backdoor-and-zerotier-zero-day-breach-lead.jpg"
source: "https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/"
---

A newly disclosed backdoor in the Debian Anacron package, tracked as CVE-2026-159651, allows local attackers to execute arbitrary payloads with root privileges. Concurrently, virtual networking provider ZeroTier suffered a breach via a zero-day flaw, while student researchers earned a $100,000 bug bounty for a Starlink terminal root access exploit. 

## What happened

Security developments across the technology sector have highlighted multiple high-profile security incidents and architectural flaws. Google security researchers uncovered a backdoor planted in the Debian Anacron job scheduler package in December 2025. The flaw grants local attackers the capability to run specific payloads with root privileges. 

In a separate incident, virtual networking solutions provider ZeroTier disclosed a security breach involving unauthorized access to internal databases, systems, and select billing information. Preliminary findings indicate that attackers exploited a zero-day vulnerability residing in ZeroTier’s Legacy Central platform. Although attackers could have potentially accessed hosted controller keys allowing network configuration manipulation, ZeroTier found no evidence that this capability was exercised.

Additionally, two university students from Austria's TU Wien successfully chained two vulnerabilities to gain root access to a Starlink satellite internet terminal, earning a $100,000 bug bounty from SpaceX. The exploit chain required local network access but did not necessitate physical contact with the hardware device. 

In the artificial intelligence sector, Anthropic CEO Dario Amodei confirmed that the company thwarted cyberattacks targeting its infrastructure around the same time Google experienced a security breach involving the theft of Gemini AI model code. Meanwhile, Florida-based healthcare provider Orlando Health suffered a cyberattack utilizing the AI-enabled hacking tool Artex, forcing the organization to take several IT systems offline.

## Technical details

The Anacron backdoor, tracked under CVE-2026-159651, is a security flaw that enables a local attacker to execute a specific payload with elevated root privileges. The vulnerability specifically targets package builds within testing and unstable branches. 

Regarding the ZeroTier incident, the attack leveraged an unpatched zero-day vulnerability in the Legacy Central platform. This intrusion vector granted unauthorized access to core internal systems and databases. Potential risks included the exposure of hosted controller keys, which could theoretically allow malicious actors to manipulate network configurations.

In the Starlink research conducted by the TU Wien students, the exploitation method involved chaining two distinct vulnerabilities together. This multi-step attack successfully compromised the terminal to achieve root access, relying purely on local network accessibility without physical tampering.

The cyberattack impacting Orlando Health involved the deployment of an AI-enabled hacking tool known as Artex. This intrusion forced the healthcare network to isolate multiple IT systems and initiate recovery procedures for electronic health record platforms and secondary applications.

## Who is affected

The software and organizations impacted by these security events include:
- Debian testing and unstable branches running the Anacron job scheduler package.
- Ubuntu 26.10 installations.
- ZeroTier and its Legacy Central platform users.
- SpaceX Starlink satellite internet terminals.
- Orlando Health IT and electronic health record systems.
- Eclipse Adoptium infrastructure, bot accounts, and Eclipse Temurin Marketplace listings.
- Cass Information Systems, specifically its TouchPoint church management software business, along with church members and donors.

## Exploitation status and timeline

- **December 2025:** Google security researchers discovered the backdoor in Debian's Anacron job scheduler package (CVE-2026-159651).
- **March:** Researchers reported the Starlink terminal remote code execution and root access vulnerability to SpaceX, which patched the flaw within hours of receipt.
- **December 20:** Orlando Health took multiple IT systems offline following an AI-enabled cyberattack utilizing the Artex tool.
- **Additional Disclosures:** ZeroTier experienced a breach via a zero-day in its Legacy Central platform (now patched). Eclipse Adoptium confirmed that compromised bot accounts exposed infrastructure credentials and marketplace listing signing keys.

## Mitigation and what to do

- **Anacron:** Patches have been released for the Anacron vulnerability (CVE-2026-159651) affecting Ubuntu 26.10 and Debian testing and unstable branches. Debian's current stable release was unaffected.
- **Eclipse Adoptium:** Adoptium rotated all affected secrets and is actively verifying the structural integrity of its infrastructure following the exposure of credentials and marketplace listing keys.
- **Starlink:** SpaceX applied a patch addressing the remote code execution flaw within hours of receiving the vulnerability report.
- **ZeroTier:** The zero-day vulnerability affecting the Legacy Central platform has been patched by the vendor.

## Response and investigation

SpaceX responded to the TU Wien student research by rapidly deploying a patch for the Starlink terminal remote code execution flaw within hours of disclosure. ZeroTier launched a preliminary investigation into the Legacy Central platform breach, concluding that although hosted controller keys were accessible, no evidence indicates they were leveraged to alter network configurations. Eclipse Adoptium confirmed its infrastructure compromise, successfully rotated compromised secrets, and initiated integrity verification procedures. Cass Information Systems identified an intrusion impacting its TouchPoint software, subsequently voiding unauthorized payments and determining that corporate and banking systems remained uncompromised. Anthropic confirmed that it successfully blocked hacking attempts directed at its infrastructure around the time of the Google Gemini code theft, prompting plans to scale up security measures.

## Sources

- [SecurityWeek](https://www.securityweek.com/in-other-news-anthropic-foils-cyberattacks-100k-starlink-hack-linux-backdoor/)
