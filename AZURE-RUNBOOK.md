# Azure Runbook — Tim Project Site (finish-the-deployment steps)

**State as of Dec 17, 2026:** the site is complete and deployment-ready in this
folder (`index.html`, `ai.html`, `data.json`, `digest.txt`,
`staticwebapp.config.json`, plus `docs.html` and the `docs/` library —
66 full-text document pages with original-file downloads). It is NOT yet
live on Azure. One blocker remains,
and it is Calvin's to clear, because it needs his sign-in and his payment
details — neither may pass through Muse:

## The blocker

Azure Static Web Apps (Free tier) requires an **Azure subscription**. Calvin's
current Azure presence is only a Microsoft Entra ID "Default Directory"
tenant (created for the OneDrive app registration, client ID
845a8347-ba77-4ab4-944a-84df1c990d65) — **no subscription exists on record**.
Creating an Azure subscription / free account requires a credit or debit card
and phone verification for identity, even though the Free tier itself costs
$0 and cannot bill overage (a Free site that exceeds 100 GB bandwidth/month
simply stops being served until the next month). Per the standing hard
limits, Muse does not create subscriptions or enter payment details.

Free-tier fit check (verified against Microsoft's pricing page, Dec 2026):
site total ≈ 6.7 MB (limit 250 MB/app), 139 files (limit 15,000) —
comfortably inside Free. (Size updated Dec 17, 2026: the Document Library
added 66 full-text document pages plus the 66 original files for download,
≈ 6.2 MB of the total.) Free also includes SSL and 2 custom domains.

## To finish (Calvin, ~10 minutes, in a browser signed in as Calvin)

1. Go to https://azure.microsoft.com/free and create the Azure free account
   (card + phone for identity verification; $200 credit, no charge for this
   site). If a subscription already exists under his account, skip this.
2. Install the Azure CLI on any machine (`https://aka.ms/installazurecli`)
   and run `az login` (signs in as Calvin in the browser).
3. From this folder (`~/workspace/tim-project/site/`), run:

   ```
   az group create -n tim-project-rg -l eastus2
   az staticwebapp create -n tim-project -g tim-project-rg -l eastus2 \
       --sku Free --source . --output-location . --app-location .
   ```

   (For a pure static folder, the simplest reliable route is the SWA CLI:
   `npm i -g @azure/static-web-apps-cli`, then `swa deploy . --deployment-token <token>`
   with the token from `az staticwebapp secrets list -n tim-project -g tim-project-rg`.
   Keep the token out of chat and out of this repo — treat it like a password.)
4. The command prints the site's default hostname
   (`https://<name>.<region>.azurestaticapps.net`). Open it in a fresh
   private window (no sign-in) and confirm: home page loads, `ai.html`,
   `data.json`, and `digest.txt` all open publicly.
5. Send the URL to Tim. Optional later: attach a custom domain (Free tier
   allows 2, SSL included).

## Updating the site (e.g. when D3 lands results)

Edit the source data, rebuild (the generator assembles `index.html`,
`ai.html`, `data.json`, `digest.txt` from the filed record), then re-run the
`swa deploy` step. The D3 section and D3-P1…P3 statuses are the expected
first update.

## Fallback if Azure stays blocked

The folder is host-agnostic static files: it deploys unchanged to any static
host (GitHub Pages, Cloudflare Pages, Netlify, or the OneDrive/rclone route)
with no code changes. Azure is Calvin's stated preference, not a technical
requirement.
