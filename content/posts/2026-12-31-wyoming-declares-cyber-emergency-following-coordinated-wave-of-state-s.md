---
title: "Wyoming Declares Cyber Emergency Following Coordinated Wave of State System Attacks"
date: 2026-12-31
status: published
category: Breaches
summary: "Wyoming has officially declared a cyber emergency following a sustained, multi-week wave of cyberattacks targeting state government systems. The incidents, which feature AI-assisted intrusions and tar"
image: "/thumbs/2026-12-31-wyoming-declares-cyber-emergency-following-coordinated-wave-of-state-s.jpg"
source: "https://securityaffairs.com/206926/cyber-crime/wyoming-declares-cyber-emergency-after-wave-of-attacks-on-state-systems.html"
---

Wyoming has officially declared a cyber emergency following a sustained, multi-week wave of cyberattacks targeting state government systems. The incidents, which feature AI-assisted intrusions and targeted attempts to steal encryption machine keys, have disrupted services across multiple state offices and made Wyoming the fourth state to declare a cyber emergency within a single month. State officials and federal agencies are currently working to contain the fallout, rebuild affected applications on clean infrastructure, and manage a broader nationwide campaign targeting government web applications.

## What happened

The string of attacks against Wyoming state systems began on December 8, escalating significantly through the Christmas holiday. The initial activity appeared on December 8 when the state's financial contractor, CGI, detected suspicious activity and proactively shut down its own systems. 

The campaign progressed rapidly over the following weeks. On December 9, attackers exploited multiple vulnerabilities to target state servers in an incident identified by the cybersecurity firm CrowdStrike. Subsequent intrusions occurred on December 20 and December 25, directly targeting state web servers and applications. According to Jeff Clines, the chief information officer at the state’s Department of Enterprise Technology Services (ETS), evidence indicates that data theft primarily occurred during the December 25 attack, which initiated at 2 a.m. before being swiftly halted.

The attacks caused disruptions to services hosted by the Governor’s Office, the Department of Health, and the Secretary of State, though critical systems including state payroll, retirement, and unemployment platforms remained operational. Secretary of State Chuck Gray anticipates that his agency's website will be fully restored by early next week. 

To combat the threat, Wyoming's technical teams are bypassing quick patches in favor of a comprehensive remediation strategy. Every service must undergo a thorough security evaluation, vulnerability remediation, and a credential reset before being brought back online. Because impacted applications are being systematically rebuilt on clean, verified infrastructure, services are returning in a phased manner. Five National Guard members and a team of threat hunters from the federal Cybersecurity and Infrastructure Security Agency (CISA) have deployed to assist local personnel.

## Technical details

The sophisticated nature of the late-December intrusions pointed technical teams toward advanced methodologies. Specifically, the attacks on December 20 and December 25 displayed characteristics of AI assistance, distinguished by their high speed and tactical complexity. Rather than deploying traditional ransomware payloads—none of which appeared in these incidents—the threat actors specifically targeted machine keys used for encryption, aiming to compromise foundational security controls within the state's digital infrastructure.

## Who is affected

The cyberattacks targeted the state systems of Wyoming, specifically impacting services managed by the Governor’s Office, the Department of Health, and the Secretary of State. The state's financial contractor, CGI, was also forced to shut down its systems on December 8 after detecting suspicious activity. 

Wyoming is part of a broader national trend. According to ETS CIO Jeff Clines, more than 25 states have faced similar attacks in what a December 29 update described as a sustained nationwide campaign targeting state web applications. Wyoming joins Maryland, Missouri, and Kansas as states that have formally declared a cyber emergency due to these attacks.

## Exploitation status and timeline

- **December 8:** The state's financial contractor, CGI, shuts down its systems following the detection of suspicious activity, marking the start of the incident wave.
- **December 9:** Attackers exploit multiple vulnerabilities to target state servers, an incident flagged by CrowdStrike.
- **December 20:** A subsequent attack targets state web servers and applications, exhibiting signs of AI assistance and targeting encryption machine keys.
- **December 25:** A further attack begins at 2 a.m. targeting web servers and applications with AI assistance; most evidence of data theft points to this incident, though it was quickly stopped.
- **December 29:** A state update characterizes the attacks as part of a sustained nationwide campaign against state web applications.
- **December 30:** Governor Mark Gordon officially signs an order declaring a cyber emergency.

## Mitigation and what to do

State officials are implementing stringent recovery procedures rather than deploying rapid software patches. Technical teams are rebuilding impacted applications on clean and verified infrastructure to ensure attackers cannot reconnect. Prior to returning online, each service must undergo a comprehensive security evaluation, vulnerability remediation, and a credential reset. Applications may also require updates and patching.

Governor Mark Gordon and state IT leadership have issued guidance for residents and local agencies:
- Stay alert for unusual activity across personal accounts.
- Exercise caution regarding unexpected emails, text messages, or phone calls requesting personal information.
- Anticipate further attempted attacks against state systems, leading to deliberate withholding of specific tactical information by officials to preserve operational security.
- Individuals directly affected by data exposure will be notified individually, directly, and promptly by the state.

## Response and investigation

Governor Mark Gordon signed the emergency declaration on Monday following briefings with incoming leadership, including Governor-elect Eric Barlow, who plans to continue the ongoing security enhancements. The state's response involves round-the-clock work by the ETS team, supported by five National Guard members and threat-hunting specialists from CISA. 

State leadership emphasized that the emergency highlights a critical shift in the threat landscape driven by the rapid advancement of artificial intelligence and its adoption by malicious actors. Lawmakers are urged to reevaluate existing defenses and acquire advanced security tools to protect digital infrastructure moving forward.

## Sources

- [Security Affairs](https://securityaffairs.com/206926/cyber-crime/wyoming-declares-cyber-emergency-after-wave-of-attacks-on-state-systems.html)
