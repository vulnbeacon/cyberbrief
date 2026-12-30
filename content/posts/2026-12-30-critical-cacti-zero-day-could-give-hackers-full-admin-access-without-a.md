---
title: "Critical Cacti Zero-Day Could Give Hackers Full Admin Access Without a Password"
date: 2026-12-30
status: published
category: Vulnerabilities
summary: "A critical security flaw in the Cacti network monitoring tool allows attackers to create a new administrator account without a password. There is no official software fix yet."
image: "/thumbs/2026-12-30-critical-cacti-zero-day-could-give-hackers-full-admin-access-without-a.svg"
source: "https://cybersecuritynews.com/cacti-zero-day-vulnerability/"
---

A critical security flaw in the Cacti network monitoring tool allows attackers to create a new administrator account without a password. There is no official software fix yet.

## What happened
A security researcher found a critical zero-day flaw in Cacti. A zero-day is a software flaw that the maker does not know about yet or has not fixed. The issue affects deployments that run Cacti behind NGINX and PHP-FPM web software. 

The problem happens when NGINX passes web requests to PHP-FPM without checking if the requested file actually exists. Because of this, Cacti can mistake a protected page for a page that does not need a login. An attacker can use this to make a permanent administrator account. With admin rights, the attacker can change settings, manage users, or delete monitored devices.

## Who is affected
Cacti versions 1.2.0 through 1.2.31 and the development branch are affected when running behind certain NGINX and PHP-FPM setups. The exact number of exposed deployments is not known yet.

## What to do
Restrict access to trusted management networks. Review your NGINX configuration and make sure NGINX checks that the requested PHP file exists before passing the request to PHP-FPM. Check every active server block that serves the Cacti directory. 

If your server was exposed, check your web server logs and look in Cacti for unknown administrator accounts, unexpected permission changes, and missing devices. Rotate your SNMP community strings if you think they were exposed. Track Cacti security advisories for an official fix.

## Source
[Critical Cacti Zero-Day Could Give Hackers Full Admin Access Without a Password](https://cybersecuritynews.com/cacti-zero-day-vulnerability/)
