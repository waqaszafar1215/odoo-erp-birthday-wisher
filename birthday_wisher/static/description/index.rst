# Customer Birthday Wisher

## Overview
A lightweight Odoo addon that adds birthday tracking to your contacts and sends automated email greetings every day.

## Features
- 🎂 **Birthday field** added to all contacts
- 📋 **Today's Birthdays** menu — see who has a birthday today at a glance
- 📋 **All Birthdays** list — browse all contacts with birthdays set
- 📧 **Automated daily email** — cron job sends a greeting email every morning
- ✉️ **Customizable email template** — edit the birthday message to match your brand

## How to Use
1. Install the module
2. Go to **Contacts → Birthdays → All Birthdays**
3. Open any contact and set their **Birthday** field
4. The cron job runs daily — customers with a birthday today receive an email automatically
5. You can also check **Today's Birthdays** manually at any time

## Configuration
No configuration needed. The cron job is enabled automatically on install.
To customize the email, go to **Settings → Technical → Email → Templates** and search for "Birthday Greeting".

## Compatibility
- Odoo 17, 18, 19
- Community & Enterprise editions
