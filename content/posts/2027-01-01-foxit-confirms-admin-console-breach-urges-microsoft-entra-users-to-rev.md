---
title: "Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets"
date: 2027-01-01
status: published
category: Breaches
summary: "Foxit has disclosed that its systems, including the Foxit Admin Console, were targeted in a coordinated cyber attack involving mass malicious sign-ins to Foxit PDF Single Sign-On (SSO) applications. T"
image: "/thumbs/2027-01-01-foxit-confirms-admin-console-breach-urges-microsoft-entra-users-to-rev.jpg"
source: "https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html"
---

Foxit has disclosed that its systems, including the Foxit Admin Console, were targeted in a coordinated cyber attack involving mass malicious sign-ins to Foxit PDF Single Sign-On (SSO) applications. The attackers exploited a cross-tenant authorization vulnerability to access customer integration settings and credentials. In response, Foxit has released an emergency hotfix and is urging Microsoft Entra users to immediately revoke app secrets and take protective measures.

## What happened

The incident involves threat actors exploiting a security flaw to gain unauthorized access to integration settings and credentials within the Foxit Admin Console. Following the breach, mass malicious sign-ins were observed targeting Foxit PDF SSO applications connected to Microsoft Entra ID. 

According to threat intelligence findings shared by Huntress, the malicious activity involved hundreds of login attempts across numerous enterprise tenants. Specifically, a single IP address utilizing a Python-based user agent executed hundreds of sign-ins within a short timeframe using client secrets linked to Foxit applications. The operation occurred in distinct passes, starting with token requests to test the validity of harvested client secrets across different enterprise tenants, followed by secondary token requests to access various cloud services where valid secrets were identified.

Foxit has stated that it is actively working to contain the security incident, monitor production infrastructure, and investigate the full scope of the breach, including which specific customers were impacted and what additional data may have been accessed.

## Technical details

The attack leveraged a cross-tenant authorization vulnerability residing within the Foxit Admin Console. This vulnerability allowed external unauthorized entities to access customer integration configurations and credentials. 

Once attackers obtained client secrets via the Admin Console flaw, they utilized Microsoft Graph and Microsoft Entra ID applications to perform automated authentication requests. The attack sequence observed by security researchers proceeded in two distinct phases:
- **Tenant Testing Phase:** The attacker initiated Microsoft Graph token requests across numerous distinct tenants to verify whether the harvested client secrets were functional.
- **Service Enumeration Phase:** In instances where the client secrets successfully authenticated, the actor requested tokens for multiple cloud and productivity services, including Azure Resource Manager, Key Vault, Storage, Cognitive Services, Machine Learning, and Exchange Online.

An exposed client secret can potentially grant access to directory information—such as user and group lists via Microsoft Graph—depending on the exact API permissions and admin consents granted to the application. If the integrated application holds broader privileges, such as Azure roles or mail permissions, the potential exposure increases significantly.

## Exploitation status and timeline

The timeline of the incident spans several weeks:
- **November 24, 2026:** The earliest sign of unauthorized activity linked to the incident was recorded.
- **December 29, 2026:** Unusual activity was officially detected inside the Foxit Admin Console at 2:52 p.m. Pacific Time.
- **December 31, 2026:** Between 07:18 and 07:34 UTC, threat actors executed rapid-fire automated sign-ins across numerous tenants using client secrets. Foxit blocked the known IP addresses involved in the attacks and began notifying affected customers.
- **January 01, 2027:** Foxit publicly confirmed the breach of its Admin Console, announced the release of an emergency hotfix, and issued urgent security guidance for Microsoft Entra users.

## Indicators of compromise

The source text identifies the following indicator of compromise associated with the attack:
- **IP Address:** `149.88.98[.]71`
- **User Agent:** `python-requests/2.34.2`

## Mitigation and what to do

Foxit has released an emergency hotfix for the Foxit Admin Console vulnerability. However, the company noted that this hotfix does not automatically revoke existing credentials. Consequently, Admin Console customers must manually perform several critical remediation steps:

- Check for unauthorized sign-ins originating from the suspicious IP address (`149.88.98[.]71`).
- Revoke the client secret on the app registration established for Foxit single sign-on (SSO) and directory synchronization, as well as any older Foxit secrets that are no longer actively in use.
- Pause directory synchronization and refrain from adding a new secret until further guidance is provided. Note that deleting the secret will halt directory sync, but SSO sign-in will continue to function unless the enterprise application is also disabled.
- Review the application's assigned permissions and historical activity. Check API permissions, admin consent, Entra directory roles (such as `User.Read.All`, `Group.Read.All`, and `GroupMember.Read.All`), and Azure role assignments.
- Review Entra audit logs and Microsoft Graph activity logs for the application on December 31, as well as Azure Activity Logs if the application holds an Azure role, searching specifically for data access, new credentials, or permission modifications.
- Export and preserve audit and sign-in logs prior to the expiration of their retention periods.

## Response and investigation

Foxit is currently monitoring its production environment, containing the incident, and investigating the full impact of the breach. The company is working to determine the exact number of affected users, which customers were compromised, and whether other internal systems or integrations were accessed. 

## Sources

- [Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html)
