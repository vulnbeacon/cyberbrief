---
title: "U.S. CISA Adds Critical SonicWall, Six Apart Movable Type, and Rocket Software Flaws to KEV Catalog"
date: 2026-12-30
status: published
category: Vulnerabilities
summary: "The U.S. Cybersecurity and Infrastructure Security Agency (CISA) has officially added three critical software flaws affecting enterprise content management, remote-access appliances, and terminal emul"
image: "/thumbs/2026-12-30-u-s-cisa-adds-critical-sonicwall-six-apart-movable-type-and-rocket-sof.svg"
source: "https://securityaffairs.com/206828/security/u-s-cisa-adds-sonicwall-sma1000-six-apart-movable-type-and-rocket-flaws-to-its-known-exploited-vulnerabilities-catalog.html"
---

The U.S. Cybersecurity and Infrastructure Security Agency (CISA) has officially added three critical software flaws affecting enterprise content management, remote-access appliances, and terminal emulation products to its Known Exploited Vulnerabilities (KEV) catalog. The newly cataloged security issues include vulnerabilities tracked as CVE-2026-139968, CVE-2026-152654, and CVE-2026-155261. These flaws carry severe potential impacts, ranging from remote code execution and authentication bypass to unauthorized access to internal corporate networks, prompting strict federal remediation deadlines.

## What happened

The U.S. Cybersecurity and Infrastructure Security Agency expanded its KEV catalog to mandate urgent patching for U.S. federal civilian executive branch (FCEB) agencies under Binding Operational Directive (BOD) 22-01. The directive requires these agencies to secure their infrastructure against the cataloged vulnerabilities to protect networks from active exploitation. The three included vulnerabilities affect a content management platform from Six Apart, remote-access management appliances from SonicWall, and browser-based terminal emulation software from Rocket Software. Evidence of active exploitation varies across the incidents, with SonicWall acknowledging suspected attacks against its hardware, while attack attribution remains undisclosed or unestablished for the other two products.

## Technical details

The three vulnerabilities cover distinct software components and attack vectors:

- **Six Apart Movable Type (CVE-2026-139968):** This code injection vulnerability affects Movable Type along with its Advanced and Premium editions. It allows a remote, unauthenticated attacker to execute arbitrary Perl code on a vulnerable server without obtaining valid credentials. The issue holds a CVSS score of 9.8 under CVSS 3.1 and 9.3 under CVSS 4.0.
- **SonicWall SMA 1000 Series (CVE-2026-152654):** This authentication bypass vulnerability exists in the REST API of the management console for affected appliances. A remote attacker with network reach to the management interface can access configuration data and modify security-related settings without authentication. The CVSS score is 9.8. When SSH is also accessible, attackers may leverage the flaw to modify SSH settings, take control of the underlying operating system, and potentially compromise a device providing remote access to corporate networks.
- **Rocket Terminal Emulator Web Edition (CVE-2026-155261):** This vulnerability stems from missing authentication for a critical function in Rocket Software's browser-based terminal emulation platform. It enables remote, unauthenticated attackers to establish TCP connections through the vulnerable software using WebSockets. Consequently, an exposed installation can be repurposed as a proxy to enumerate internal networks and connect to hosts that are otherwise inaccessible from the public internet, paving the way for reconnaissance and subsequent infrastructure attacks. The vulnerability carries a CVSS score of 7.2 under CVSS 3.1 and 6.9 under CVSS 4.0.

## Who is affected

The vulnerabilities impact the following specific software versions and product lines:
- **Six Apart Movable Type:** Movable Type, Movable Type Advanced, Movable Type Premium, and specific release versions prior to patches issued on December 22.
- **SonicWall SMA 1000 Series:** Appliances including models 6210, 7210, and 8200v running vulnerable firmware version 12.4.3-03670 and earlier releases in the 12.4.x branch.
- **Rocket Software Rocket Terminal Emulator Web Edition (RTE Web):** All 10.x versions of RTE Web.

## Exploitation status and timeline

Active exploitation has been confirmed or suspected across the affected products:
- **December 22:** Six Apart released security updates covering Movable Type versions 9.3.3, 9.0.13, 8.8.9, and Premium version 2.21.
- **December 24:** JPCERT/CC reported that Six Apart observed attacks exploiting CVE-2026-139968 in the wild.
- **December 28:** CISA added CVE-2026-139968, CVE-2026-152654, and CVE-2026-155261 to its KEV catalog.
- **December 31:** CISA established this date as the mandatory remediation deadline for U.S. federal civilian agencies under BOD 22-01.

While CISA's inclusion confirms active exploitation in the wild, public details regarding threat actors or specific ransomware campaigns remain unspecified for Movable Type and Rocket Terminal Emulator Web Edition. For SonicWall, the vendor acknowledged suspected exploitation attempts without confirming successful system compromises or naming responsible threat groups.

## Mitigation and what to do

Vendors and security authorities have issued specific guidance and fixes:
- **Six Apart Movable Type:** Apply the security updates released on December 22, which cover versions 9.3.3, 9.0.13, 8.8.9, and Premium version 2.21.
- **SonicWall SMA 1000 Series:** Upgrade to firmware version 12.4.3-04052. If immediate installation is not possible, administrators are advised to restrict access to management interfaces and SSH.
- **General Guidance:** U.S. federal civilian agencies must address all three vulnerabilities by December 31. Private organizations are also strongly advised by security experts to review the KEV catalog and secure their infrastructure.

## Response and investigation

SonicWall's investigation guidance recommends that organizations check for suspicious API requests, unfamiliar SSH logins, unauthorized SSH keys, and unexpected user accounts or scheduled tasks. While SonicWall noted suspected exploitation attempts, successful customer system compromises had not been confirmed at the time of initial findings. 

## Sources
- [U.S. CISA adds SonicWall SMA1000, Six Apart Movable Type, and Rocket flaws to its Known Exploited Vulnerabilities catalog](https://securityaffairs.com/206828/security/u-s-cisa-adds-sonicwall-sma1000-six-apart-movable-type-and-rocket-flaws-to-its-known-exploited-vulnerabilities-catalog.html)
