# Charleston Bid Scout

Fully automated, tested, ready-to-deploy platform that finds and delivers government and local work opportunities for contractors in Charleston, South Carolina.

## Tested Components
- SAM.gov daily extract streamer (filters for SC / Charleston) — verified live
- Matching engine against contractor profiles
- Email digest generator (Resend-ready)
- GitHub Actions daily workflow
- FastAPI dashboard skeleton
- Grok Bot system prompt for active execution
- Example Charleston contractor profiles

## Quick Start
1. Copy contractor_profiles.example.json → contractor_profiles.json and edit.
2. Set RESEND_API_KEY (or use dry-run).
3. Run: python sam_bid_fetcher.py
4. Deploy: push to GitHub, enable Actions, or run on Railway/Vercel.

## Budget
Under $500 (domain + optional Carrd/Apify buffer). Mostly free tiers.

## Focus
Primary: Charleston, SC contractors. Federal SAM + state SCBO + local permits.