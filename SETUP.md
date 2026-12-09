# Charleston Bid Scout — Remaining Setup Checklist

## Already Live
- Daily Automation at 07:00 ET (unattended starting tomorrow)
- Grok Bot Charleston Bid Scout executing
- Public repo with fetcher, landing, profiles, workflow
- Workflow is active and a manual run has been triggered

## Items that require your action

### 1. Enable / verify GitHub Actions (if using that path)
- Go to https://github.com/Zinnfindel/charleston-bid-scout/actions
- If prompted, click "Enable Actions"
- The workflow "Daily Charleston Bid Scout" is already present and was manually triggered

### 2. Real contractor profiles
- Edit `contractor_profiles_charleston.json` with real emails, NAICS, and preferences
- Or send them to the Charleston Bid Scout bot

### 3. Domain
- Register a domain (Namecheap, Cloudflare, etc. ~$12/year)
- Point it at a free host (Vercel, Netlify, or GitHub Pages) that serves `landing.html`

### 4. Stripe Payment Link
1. Create a free Stripe account
2. Create a Product + Price ($39/mo or $79/mo)
3. Create a Payment Link
4. Paste the link into `landing.html`

### 5. Optional SAM.gov API key
- Free account at sam.gov → Account Details → request Public API Key
- Provide it to the bot when it requests the secret

### 6. First unattended cycle
- Tomorrow morning the Automation and bot will run automatically
- Check the bot chat or your email for the digest

All autonomous pieces are already scheduled. The system will execute for Charleston without further prompts from this conversation.
