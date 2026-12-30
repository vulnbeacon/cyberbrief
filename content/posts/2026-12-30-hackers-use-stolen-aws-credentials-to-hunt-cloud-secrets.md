---
title: "Hackers Use Stolen AWS Credentials to Hunt Cloud Secrets"
date: 2026-12-30
status: published
category: News
summary: "Hackers used stolen Amazon Web Services credentials to read secrets and gather cloud server data very quickly using automation."
image: "/thumbs/2026-12-30-hackers-use-stolen-aws-credentials-to-hunt-cloud-secrets.svg"
source: "https://cybersecuritynews.com/hackers-use-stolen-aws-credentials/"
---

Hackers used stolen Amazon Web Services credentials to read secrets and gather cloud server data very quickly using automation.

## What happened
Between September 30 and October 16, 2026, hackers used stolen Amazon Web Services (AWS) credentials from eight identities across four accounts. The activity was very fast, with a single role session making 56 requests for server data in just 141 milliseconds. 

Researchers traced the source of the requests to a server cluster in Hong Kong. They found an open-source offensive security framework called CyberStrikeAI on one of the servers. The available evidence does not show how the hackers stole the credentials or if an artificial intelligence model made decisions during the attack.

## Who is affected
Amazon Web Services (AWS) users whose credentials were stolen.

## What to do
Cloud teams should review what exposed identities could access. Rotate compromised keys, revoke affected sessions, and check command history for evidence of execution. Remove secrets from virtual machine startup scripts and restrict who can read them. AWS recommends using short-lived role credentials and storing remaining keys in a managed secrets service.

## Source
[Hackers Use Stolen AWS Credentials to Hunt Cloud Secrets as AI Attack Infrastructure Emerges](https://cybersecuritynews.com/hackers-use-stolen-aws-credentials/)
