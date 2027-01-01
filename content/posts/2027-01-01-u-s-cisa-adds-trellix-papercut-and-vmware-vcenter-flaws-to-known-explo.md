---
title: "U.S. CISA Adds Trellix, PaperCut, and VMware vCenter Flaws to Known Exploited Vulnerabilities Catalog"
date: 2027-01-01
status: published
category: Vulnerabilities
summary: "The U.S. Cybersecurity and Infrastructure Security Agency (CISA) has added a series of critical security flaws impacting Trellix, PaperCut, and VMware vCenter products to its Known Exploited Vulnerabi"
image: "/thumbs/2027-01-01-u-s-cisa-adds-trellix-papercut-and-vmware-vcenter-flaws-to-known-explo.jpg"
source: "https://securityaffairs.com/206961/security/u-s-cisa-adds-trellix-papercut-and-vmware-vcenter-flaws-to-its-known-exploited-vulnerabilities-catalog.html"
---

The U.S. Cybersecurity and Infrastructure Security Agency (CISA) has added a series of critical security flaws impacting Trellix, PaperCut, and VMware vCenter products to its Known Exploited Vulnerabilities (KEV) catalog. The additions follow confirmed zero-day attack chains and active exploitation against internet-facing servers. Federal civilian executive branch (FCEB) agencies, as well as private organizations, have been urged to remediate the vulnerabilities within strict deadlines to secure their networks.

## What happened

The U.S. Cybersecurity and Infrastructure Security Agency updated its KEV catalog to include eight vulnerabilities across software platforms from Trellix, PaperCut, and Broadcom VMware. According to vendor disclosures, the most serious incidents involved active zero-day attack chains targeting internet-facing servers. 

Trellix confirmed a zero-day attack chain where malicious actors targeted internet-facing HX appliances. Similarly, PaperCut disclosed attacks against internet-facing servers involving chains of up to four separate vulnerabilities. While vendors and agencies have not publicly attributed these campaigns to specific threat actors, the targeted nature of the exploits has prompted urgent warnings and mandated remediation timelines for U.S. federal agencies under Binding Operational Directive (BOD) 22-01.

## Technical details

The catalog additions cover a wide range of vulnerability types, severity ratings, and component failures across the three affected software ecosystems:

- **CVE-2026-13403 (Trellix HX Console):** A Server-Side Request Forgery (SSRF) vulnerability affecting the PDF generation endpoint with a CVSS 4.0 score of 10.0. An unauthenticated attacker can access this endpoint without authorization by supplying a specially crafted code query parameter, allowing them to execute arbitrary commands on the appliance.
- **CVE-2026-94182 (PaperCut NG/MF):** A weak authentication vulnerability in the Release Station XML-RPC functionality carrying a CVSS 4.0 score of 9.3. An unauthenticated remote attacker with network access to the Application Server can obtain a valid authentication token under certain circumstances. This allows them to access restricted functions such as user enumeration, user information access, card PIN resets, internal account creation, print job control, and credential-guessing attacks against connected directory services.
- **CVE-2026-107101 (Trellix HX Console 10.0.5):** An authentication bypass caused by HTTP Host header injection, carrying a CVSS 4.0 score of 9.2 and a CVSS 3.1 score of 9.8. Unauthenticated attackers can manipulate the Host header to bypass authentication checks and gain access to protected information.
- **CVE-2026-107105 (Trellix HX Console):** An authentication bypass vulnerability rated with a CVSS 4.0 score of 9.2. It permits an unauthenticated remote attacker to bypass application authorization controls by sending specially crafted data, enabling the unauthorized upload of arbitrary files to the security content update directory. This flaw is chainable with CVE-2026-107101 and CVE-2026-13403 to compromise an internet-facing appliance.
- **CVE-2026-149566 (VMware vCenter):** An authenticated OS command injection vulnerability in the sendmail workflow with a CVSS score of 7.2. An attacker with network access and administrative privileges can execute arbitrary commands on the server.
- **CVE-2026-160616 (PaperCut NG/MF):** An insufficient access control vulnerability in an external API, carrying a CVSS 4.0 score of 7.1. An authenticated attacker with limited privileges and network access can bypass authorization checks to modify configuration and integration settings restricted to privileged users, potentially disabling security controls.
- **CVE-2026-160618 (PaperCut MF):** A vulnerability caused by insufficient validation of destination folders supplied through an external API during scan job processing, carrying a CVSS 4.0 score of 5.9. On servers configured with a scan-to-folder action, an attacker with privileged access can specify a destination path and write files containing attacker-controlled data to any directory accessible to the Application Server account.
- **CVE-2026-160619 (PaperCut MF):** A Java deserialization vulnerability in certain device integrations rated with a CVSS 4.0 score of 9.2. Under specific conditions, an unauthenticated attacker with network access who can place a specially crafted file in a sensitive location can trigger deserialization and execute arbitrary code with Application Server account privileges.

## Who is affected

The vulnerabilities impact software components provided by three vendors:
- **Trellix HX:** Affected versions include Trellix HX Console and specifically Trellix HX Console version 10.0.5.
- **PaperCut NG/MF:** Affected products include PaperCut NG and PaperCut MF, including instances running version 24 or earlier, as well as specific configurations utilizing Release Station XML-RPC functionality, external APIs, and scan-to-folder actions.
- **Broadcom VMware:** Affected systems include VMware vCenter.

## Exploitation status and timeline

Attackers have actively exploited several of these vulnerabilities in the wild. Trellix confirmed a zero-day attack chain on December 5, 2026, after receiving reports from a small number of customers regarding compromised internet-facing HX appliances. PaperCut published a security bulletin on December 29, 2026, confirming attacks against internet-facing servers where threat actors chained up to four vulnerabilities and multiple exploitation steps to achieve remote code execution. 

CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618, and CVE-2026-160619 to its KEV catalog on December 30, 2026. Broadcom VMware's vCenter vulnerability was reported by Mandiant researchers Bryce Greathouse, Steve Rasch, Jayson Frost, and John Palmisano. PaperCut credited security researcher Aharon Shuvax for reporting CVE-2026-160616, CVE-2026-160618, and CVE-2026-160619.

## Mitigation and what to do

Vendors and security agencies have outlined specific steps to secure vulnerable environments:
- **Trellix:** Customers must ensure their HX appliances have received the latest security content and hotfixes. Trellix has deployed additional security measures to detect and remove malicious code and associated artifacts.
- **PaperCut:** The vendor recommends upgrading installations to version 26.0.8 or 25.0.15. PaperCut noted that no fixes are available for version 24 or earlier. Additional configuration changes were also advised alongside initial patches for CVE-2026-94182.
- **VMware:** Administrators should apply the security updates specified in Broadcom’s advisory for vCenter.

CISA has established mandatory remediation deadlines for federal civilian agencies under BOD 22-01:
- **January 2, 2027:** Deadline for CVE-2026-13403, CVE-2026-94182, CVE-2026-107101, CVE-2026-107105, CVE-2026-149566, and CVE-2026-160619.
- **January 13, 2027:** Deadline for CVE-2026-160616 and CVE-2026-160618.

Experts recommend that private organizations also review the KEV catalog and address these vulnerabilities within their infrastructure.

## Sources
- [U.S. CISA adds Trellix, PaperCut, and VMware vCenter flaws to its Known Exploited Vulnerabilities catalog](https://securityaffairs.com/206961/security/u-s-cisa-adds-trellix-papercut-and-vmware-vcenter-flaws-to-its-known-exploited-vulnerabilities-catalog.html)
