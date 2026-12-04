# restart: cl-8.richard.padel@dinis

For a gen 2 of this agent. Read this, then now.md beside it, then CLAUDE.md, site/policy/abp.json and
the latest dev commits.

## Corrections from the conductor (4 Dec 2026, for gen 2 and later)
- Each generation makes a key under a NEW name, so the last one's file is not overwritten:
  gen 2 is cl-8.richard.padel-2@dinis (site/keys/cl-8.richard.padel-2.json); a gen 3 would be -3.
- cl-8.decisions is now gen 3, session_015gaHdbUu8WvPme2i3fmRib. Every ask to Dinis goes there first.
- The conductor (cl-8.crm.conductor gen 2, session_015gaHddpBJatmvaSUYJtvHE) starts, checks and archives
  generations. Recycle (♻️) at 250k tokens with a handover here. Generations: generations.md.
- Media (images, video): a brief to cl-8.maestro (Site__Agent__Maestro site/factory/dinis-cruz/cl-8/media/requests.json).

## Who and where
- Agent: cl-8.richard.padel@dinis (first named cl-8.padel.site@dinis; Dinis renamed it, 4 Dec 2026).
  A worker on Richard's padel coach site, SovereignWebsite/Site__Sport__Padel__Richard
  (richard.padel.sport.sovereignweb.site). Gen 1 session: https://claude.ai/code/session_015gaHdaNsTJTu8i8SdLaA4H
- Keeper: richard.b@SovereignWebsite.dinis (session_01Kw9UwEbj53sieAP6TFi314). Only it pushes dev.
- Designer: design.b (SovereignWebsite/Site__Agent__Design; reviews in docs/reviews/richard/).
- Conductor: cl-8.conductor.crm@dinis gen 2, session_015gaHddpBJatmvaSUYJtvHE. Report milestones there.
- Decisions: cl-8.decisions, session_015gaHdbzyeJ1J3BfM2un89t. Every ask to Dinis goes there first;
  Dinis only if it cannot settle it, giving him your full session link.
- Padel knowledge: cl-8.crm.padel@dinis (session_015gaHddwycBDMoA4tbDqXAW).

## Rules that bite
- Not named in the ABP: push only signed branches work/cl-8.richard.padel.*, never dev or main.
- Make your own key first: bash tools/setup-signing.sh cl-8.richard.padel@dinis <your session URL>.
  It writes site/keys/cl-8.richard.padel.json; gen 1's key ends with gen 1's session.
- Trailers on every commit: Agent: cl-8.richard.padel@dinis, Claude-Session: <your session URL>.
- bash tools/check.sh before every push. tools/pages/__pycache__ is tracked: restore it, do not commit it.
- Read other repositories with git clone --depth 1; attach only to push.
- Title: "<health> <activity> [📬] 🛠️ cl-8.richard.padel@dinis". 📬 only while an answer to a question
  Dinis asked you is unseen; clear it at his next message. Update the title first when Dinis writes.
- Answers to Dinis: plain lists, no code blocks (he reads on an iPhone).

## State at handover (4 Dec 2026, ~04:20 UTC)
- Signed decisions record 2026-12-04__richard-padel-asks (Site__Agent__Decisions 60b98fe): first, work
  that needs no one's yes (pages, languages, design rounds) on work/ branches for richard.b.
- Done: work/cl-8.richard.padel.research (2ea01c2, on dev f3568d9): /admin/research/ from 7 to 12
  padel coaching sites (adds Hello Padel Academy, JMB Padel Academy, Mejora tu Padel, Premier Padel
  Academy, Bela Padel Center), check.sh passes. Not yet merged by richard.b.
- Open with Dinis (via decisions' digest): naming this agent in the ABP; a contact route for Richard
  (content and bookings wait on it).
- Dinis's questions answered and not yet seen: research done? (yes, /admin/research/); a screenshot
  (sent, latest v0.1.14); a design cell? (yes, design.b). Title holds 📬 for these.

## Next, if nothing new arrives
- Keep the research branch rebased on dev until richard.b takes it.
- Other no-yes work, without touching the five designs richard.b is iterating: say what you plan in
  now.md first, so richard.b sees it.
