---
title: "P7 iPhone Stealer Hides C2 Servers Inside Nike, Facebook, and Telegram Logos"
date: 2026-12-30
status: published
category: Malware
summary: "A sophisticated iOS data-stealing campaign has been uncovered by threat intelligence researchers, deploying a novel malware dubbed P7. The threat actor utilizes steganography—specifically hiding comma"
image: "/thumbs/2026-12-30-p7-iphone-stealer-hides-c2-servers-inside-nike-facebook-and-telegram-l.svg"
source: "https://securityaffairs.com/206879/malware/p7-iphone-stealer-hides-c2-servers-inside-nike-facebook-and-telegram-logos.html"
---

A sophisticated iOS data-stealing campaign has been uncovered by threat intelligence researchers, deploying a novel malware dubbed P7. The threat actor utilizes steganography—specifically hiding command-and-control (C2) server addresses within standard public images of well-known brand logos like Nike, Facebook, and Telegram—to bypass traditional network blocking and steal sensitive user data across more than 90 countries.

## What happened

Security researchers from iVerify have revealed an active, multi-customer campaign where attackers share and resell the P7 iPhone stealer tool. Earlier iterations of the malware suffered from hardcoded server addresses embedded directly into the binary code, making it trivial for defenders to block the infrastructure. To circumvent this, the newer variant fetches a brand logo from public cloud storage first, extracting the concealed C2 server location before exfiltrating data.

Investigators decoded 3 of these images—specifically a Nike swoosh, a Facebook logo, and a Telegram logo—each tied to a separate customer account or channel within a DarkSword-derived exploit kit. Security firm Report URI expanded the investigation and found another 33 hidden channels distributed across the exact same 25 cloud storage buckets, bringing the known total of distinct channels to 36. 

The infrastructure has been operational since June, propagated through at least 107 active websites by late December. These distribution vectors frequently masqueraded as fake streaming services offering short dramas or books, sometimes advertised using Google display ads. Other malicious campaigns leveraged localized phishing themes, such as fake Taiwanese financial personalities, fraudulent Bank of the Philippine Islands websites, and messages impersonating a Danish parcel delivery company. Despite localized themes, victims span more than 90 countries and territories, with significant concentration in Mexico, Egypt, Ghana, Vietnam, and the Philippines.

Investigators assess with moderate confidence that a single operator based in mainland China manages the framework and rents or sells the malware kit to various customers, driven primarily by financial motivation due to the intense focus on cryptocurrency assets.

## Technical details

The P7 malware functions as a comprehensive data-stealing tool for iOS devices, harvesting high-value targets from infected phones. Stolen data includes:
- Saved passwords and security tokens from the iPhone keychain.
- Cryptocurrency wallet data cross-referenced against 62 different app identifiers.
- Apple Notes and WeChat message databases.
- Photo and chat data originating from WhatsApp and Telegram.

A newer build incorporates a keystroke logger specifically tailored to target cryptocurrency wallet applications, though copies examined by iVerify lacked a configured server address for the logger, meaning it currently records activity without reporting back home.

The standout technical feature of P7 is its use of steganography to hide infrastructure. The malware downloads a 512-by-512 pixel PNG image (such as a corporate logo) from public cloud buckets. It then reads the least significant bit (LSB) of every red, green, and blue color value across the image pixels, combining these bits to reconstruct the hidden C2 server data. Because the alterations are microscopic, the downloaded image appears entirely normal to any casual observer. 

This multi-customer architecture complicates defensive detection. Each channel employs an individual encryption key, meaning the analysis of one customer's image yields no visibility into the data hidden inside another's. Operators can seamlessly change their command servers simply by swapping out the uploaded image file in the cloud storage bucket, forcing security teams to continually update blocklists. Furthermore, if a bucket goes offline, the stealer automatically falls back to alternative active buckets.

Older iPhones face an additional vector: upload servers also collect data from a secondary stealer linked with high confidence to Coruna, an iOS exploit kit initially documented by Google. This secondary implant targets devices running iOS 13 through 17, shares internal code names and an unusual HTTP header with Coruna, and extracts WhatsApp account data and Telegram files alongside message attachments.

## Who is affected

The campaign targets iPhone users globally. Devices running iOS 13 through 17 are specifically impacted by the secondary Coruna-linked stealer, while overall infections have been recorded across more than 90 countries and territories, most notably in Mexico, Egypt, Ghana, Vietnam, and the Philippines.

## Exploitation status and timeline

- **June:** The underlying infrastructure and campaign activity began.
- **March:** Google initially described the Coruna iOS exploit kit.
- **December 22:** Researchers reported the malicious cloud storage buckets to all three hosting providers. AWS successfully disabled all six buckets on its platform, while Alibaba and Tencent had not responded by the time of publication, leaving 19 buckets online.
- **Late December:** At least 107 active websites were actively distributing the largest customer's malware kit.

## Mitigation and what to do

Defenders face a difficult detection landscape because blocking entire Amazon or Alibaba domains would break thousands of legitimate applications. However, security researchers recommend specific defense and remediation steps:
- **Device Updates:** Users should update their devices to iOS 27.3.1, or iOS 18.7.13 for devices incapable of running iOS 27. For legacy hardware that Apple no longer updates, users should update to iOS 16.7.16 or iOS 15.8.8.
- **Network Monitoring:** Security teams are advised to hunt for the 25 known bucket hostnames within historical DNS logs dating back to June. 
- **Traffic Analysis:** Network administrators should monitor for iPhones establishing outbound connections on ports 20110 or 20120.
- **Domain Blocking:** While domain and bucket blocking remain worthwhile initial measures, researchers warn they are insufficient on their own because operators can instantly swap images inside existing buckets or introduce new bucket names in subsequent builds without altering the underlying malware code.

## Sources

- [P7 iPhone Stealer Hides C2 Servers Inside Nike, Facebook and Telegram Logos](https://securityaffairs.com/206879/malware/p7-iphone-stealer-hides-c2-servers-inside-nike-facebook-and-telegram-logos.html)
