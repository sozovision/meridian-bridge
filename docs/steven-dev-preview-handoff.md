# Pocket Designer: Steven's dev preview — context and next steps

_Last updated: Dec 18, 2026_

## Goal

Steven designs on his own fork of the Pocket Designer web app (pocketdesigner.app) and deploys it as a preview in **his own Vercel account**. The preview should work like the live app, but use a **separate dev database** with fake data, so nothing he does touches real clients.

## What's already done

**Dev database (Supabase)**
- New project `pocketdesigner-pass-dev`, ref `zkoyompuudeiknfmwomy`, URL `https://zkoyompuudeiknfmwomy.supabase.co`. Same organization and region as the live project.
- All 43 migrations from `supabase/migrations` are applied, so the structure matches live. **No live data was copied.**
- Sample data was added from `supabase/seed.sql`:
  - a fake client, "Maple & Moss Café", on the Small pocket plan, with brand colours, voice, design rules and studio settings
  - a test client login, `dev-client@example.com`
  - a test admin login, `dev-admin@example.com` (for `/admin`)
  - a client folder linked to the café
- The test password is shared by Cherry privately. It isn't written here.
- `seed.sql` is only in Cherry's local copy (commit e9b676a, not pushed), so Steven's fork won't have it. He doesn't need it, because it has already run.
- The seed stops if a database already has real clients, so it can't add test data to live.
- Cherry's repo is linked back to the live project.

**Environment variables in Steven's Vercel project (Preview only)**

| Name | Type | Status |
|---|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | Config | Added (dev project) |
| `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | Config | Added (dev project) |
| `SUPABASE_SECRET_KEY` | Secret | Added (dev project, shared privately by Cherry) |
| `ANTHROPIC_API_KEY` | Secret | New key just for this preview |
| `GEMINI_API_KEY` | Secret | New key just for this preview |
| `OPEN_AI_KEY` | Secret | New key just for this preview |

**Skipped on purpose**
- **Stripe** (`STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`): checkout won't work in the preview.
- **Seedream** (`BYTEPLUS_API_KEY`) and **Higgsfield** (`HIGGSFIELD_API_KEY`): not used.
- **`LOGIN_VAULT_KEY`**: without it, the app falls back to `SUPABASE_SECRET_KEY`, which here is the dev one. So it stays separate from live.

## What Steven needs to do next

1. **Add `NEXT_PUBLIC_APP_URL`** (Config, Preview only) in his Vercel project.
   - Value: his branch's stable preview address, from Vercel → Deployments → latest preview → Domains. It ends in `.vercel.app` and contains `-git-<branch>`.
   - Write it with `https://` and no slash at the end.
   - Don't use the address with random letters, because it changes on every deploy. Don't use `pocketdesigner.app`.
   - Optional later: `staging.pocketdesigner.app`. Steven adds the domain in Vercel, and Cherry adds the DNS record it shows.
2. **Redeploy fresh**, so Vercel picks up all the new variables. Use a new deploy (push a commit, or Redeploy without the build cache). Redeploying an old build won't see new variables.
3. **Check it works (step 6.2):**
   - Open `<preview address>/login` and sign in with `dev-client@example.com`. He should land in the café's studio.
   - Try the admin login at `/admin`.
4. **If there's an error,** copy the error text from Vercel's build log, or the browser, and send it to Cherry. Leave out any key values. An error came up on the first redeploy, and it hasn't been seen or fixed yet.

## Rules for the preview

- **Never** put live database keys or the live `SUPABASE_SECRET_KEY` in the preview. Only the dev project's keys.
- **Never** put real client data in the dev database. Make test data with fake names and `example.com` emails.
- **AI calls cost real money.** Every design in the preview uses the Claude, Gemini and OpenAI keys. Those are separate keys, so Cherry can track and switch them off apart from live.
- **Keep secrets out of chat, email and the repo.** If a dev key leaks, make a new one in the dev project's API Keys page, and the old one stops working.
- **Changes to the database structure go through migrations** in `supabase/migrations`. Never change the live database from the preview.
- **Product rules** that apply to any design work:
  - The three workers are always called "Pocket Designer (Claude)", "Image Model" and "Studio Code".
  - Use the square PD logo. sōzō appears only in the footer, as "created by sōzō".
  - For food, it's AI-assisted design on real photos, never "AI-generated".
