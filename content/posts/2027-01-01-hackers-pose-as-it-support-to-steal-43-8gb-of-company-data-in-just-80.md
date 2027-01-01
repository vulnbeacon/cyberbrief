---
title: "Hackers Pose as IT Support to Steal 43.8GB of Company Data in Just 80 Minutes"
date: 2027-01-01
status: published
category: Malware
summary: "A sophisticated cyber-espionage campaign has come to light involving threat actors posing as IT support staff to deceive company employees. During a specific intrusion on November 27, 2026, the malici"
image: "/thumbs/2027-01-01-hackers-pose-as-it-support-to-steal-43-8gb-of-company-data-in-just-80.jpg"
source: "https://cybersecuritynews.com/hackers-pose-as-it-support/"
---

A sophisticated cyber-espionage campaign has come to light involving threat actors posing as IT support staff to deceive company employees. During a specific intrusion on November 27, 2026, the malicious actors successfully exfiltrated roughly 43.8 GB of sensitive corporate data to Azure cloud storage within a mere 80 minutes. Security researchers from Palo Alto Networks’ Unit 42 uncovered the campaign, linking it to variants of the SynkLoader malware deployed through deceptive help desk tactics and remote support tools.

## What happened
The malicious campaign ran from November 20 to December 10, 2026. During this period, the attackers initiated contact with employees via external chat platforms and voice calls. They manipulated workers into using remote support tools or executing unauthorized files and commands. This approach mirrors earlier Microsoft Teams helpdesk scams. 

Investigators confirmed three distinct intrusions at a single targeted organization, while lookups and connections involving identical infrastructure at two other organizations did not yield evidence of a successful breach. During the November 27 intrusion, the hackers spent approximately 80 minutes uploading nearly 43.8 GB of stolen files. Security researchers noted that this timeframe represents the data upload phase rather than the total duration of the initial contact to the final stages of the intrusion.

## Technical details
The campaign relied on variants of the SynkLoader malware, which features a Python backdoor—a program that enables attackers to communicate with and control an infected computer. Threat intelligence researchers documented two primary delivery vectors used in the attacks:

- **Batch File Dropper:** On November 20, a file named `DefenderUpdate.bat` unpacked a portable copy of Python into a randomly named folder located within the user's local application data directory. It subsequently launched a backdoor script called `nn.py`. Investigators also observed the use of scheduled tasks bearing random names alongside hidden command windows to enumerate folders.
- **Windows Installer:** On December 10, a Windows installer labeled `FactAuth` delivered a variant of the same backdoor following a remote support session. 

Despite utilizing different initial delivery methods—such as the batch script versus the Windows installer—both paths ultimately placed Python into a nine-character folder and executed `nn.py`. This shared behavioral pattern provides defenders with a consistent signature to search for beyond merely tracking individual installer names.

For data exfiltration, the attackers leveraged Microsoft’s legitimate `AzCopy` utility to upload files directly to Azure cloud storage. Unit 42 observed the utility targeting 28 distinct file extensions. The targeted formats spanned a wide variety of sensitive enterprise data, including Outlook archives, spreadsheets, database backups, QuickBooks files, and AutoCAD drawings. While this extension list outlines what the threat actors searched for, it does not confirm that every targeted file type was successfully copied in every instance.

## Who is affected
The campaign specifically targeted corporate environments, with investigators confirming three intrusions at a single unnamed organization. Connections and infrastructure lookups were also traced to two other organizations, though those connections did not establish a confirmed breach. 

## Exploitation status and timeline
The malicious campaign active window spanned from November 20, 2026, to December 10, 2026. Key milestones within the timeline include:
- **November 20, 2026:** Attackers deployed the `DefenderUpdate.bat` delivery method.
- **November 27, 2026:** Threat actors executed an 80-minute data exfiltration session, stealing approximately 43.8 GB of data.
- **December 10, 2026:** A second delivery method utilizing the `FactAuth` installer deployed the backdoor following a remote support session.
- **December 29, 2026:** Researcher Or Cohen published a threat intelligence note documenting the delivery methods and technical findings.

## Indicators of compromise (IOCs)
Investigators identified several technical artifacts, file hashes, domains, and cloud storage hosts associated with the campaign:

- **SHA-256 Hashes:**
  - `e448c68fe2f59aa63f398dfb2796e2b6e9b67a80e09e49cfec6e9a065b68244e` (`wmbupd.msi`, FactAuth installer)
  - `0ae6de85506edd19c81335ad628e9254b5b1a059995bb5b0ef1db18f03313703` (`DefenderUpdate.bat`, batch dropper)
- **Staging Hosts:**
  - `gearstechlow.blob.core.windows[.]net` (Hosted `wmbupd.msi`)
  - `cloudmint.blob.core.windows[.]net` (Hosted `DefenderUpdate.bat`)
- **Upload Destinations (Data Exfiltration):**
  - `tracemesh.blob.core.windows[.]net`
  - `devanvil.blob.core.windows[.]net`
- **Command and Control (C2):**
  - `servpackage[.]com` / `216.245.184[.]11` (Domain and associated IP)
  - `updateng.southcentralus.cloudapp.azure[.]com`
  - `updapi.centralus.cloudapp.azure[.]com`
  - `msdocker.centralus.cloudapp.azure[.]com`
  - `localweb.centralus.cloudapp.azure[.]com`
- **MSI Information:**
  - UpgradeCode: `{BD8D1EDE-0B01-44A4-83F7-00382729959B}` (`FactAuth` installer; associated custom action: `LaunchGUP`)
- **Filenames:**
  - `DefenderUpdate.bat`, `wmbupd.msi`, `start.py`, `nn.py`, `ML.txt`
- **Installation Path:**
  - `C:\Users\[username]\AppData\Local\<9-char>\nn.py`
- **Legitimate Public Endpoint (Do Not Block):**
  - `ethereum-sepolia-rpc.publicnode.com`

## Mitigation and what to do
Because `AzCopy` is a standard, legitimate Microsoft utility, its mere presence on a system does not establish a breach. Security teams must analyze surrounding activities to detect unauthorized use. Investigators are advised to check for instances of `AzCopy` executing directly from a user’s Downloads folder, correlate this execution with remote support sessions, monitor for unusual Python launches, and inspect outbound network transfers to the reported storage hosts.

When reviewing Azure Storage forensic logs, security professionals should check records controlled by their organization and combine endpoint and network logs to investigate data transfers moving to external accounts. Unit 42 specifically recommends blocking exact malicious cloud hostnames rather than attempting to block entire Azure domains or shared IP addresses. Additionally, employees should be trained to independently verify unexpected support requests through official company help desk channels prior to granting remote access or executing files.

## Sources
- [Hackers Pose as IT Support to Steal 43.8GB of Company Data in Just 80 Minutes](https://cybersecuritynews.com/hackers-pose-as-it-support/)
