# Vow waitlist

The waitlist site for Vow (Windows 11 distraction blocker, launching 20 Dec 2026) lives at https://getvow.vercel.app and nowhere else.

The real page is `site/index.html`. The `index.html` at the repo root only forwards old GitHub Pages visitors to the Vercel site.

Deploying: Vercel is not linked to this repo. After changing `site/index.html`, deploy it with the Composio Vercel tool `VERCEL_CREATE_NEW_DEPLOYMENT` (name and project `getvow`, teamId `team_LGwQcoQz2xlIG5oPpJd3xaRw`, target `production`, three files: `index.html`, `privacy.html` and `vercel.json`, each with the contents of the same file under `site/`). Leave out `vercel.json` and links such as /yt stop working. Then check https://getvow.vercel.app/yt shows the new page.

Signups go to a Google Form ("Vow waitlist") owned by the Vow account; responses land in the Sheet "Vow waitlist emails". The form has two fields: email (entry.1111650885) and "Where did you find Vow?" (entry.309592236). The site fills the second from the dropdown plus any ?ref= in the link.
