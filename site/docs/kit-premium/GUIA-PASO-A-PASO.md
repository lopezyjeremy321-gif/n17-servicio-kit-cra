# CRA Readiness Kit · Step-by-step guide

Preparation material, not legal advice. Budget: one afternoon for steps 1–4, one hour for the drill.

1. **Copy the workflow.** Put `release-cra.yml` in `.github/workflows/`. Push a tag `v0.0.1-test`. Check that the release
   has `sbom.cdx.json`, `sbom.spdx.json`, their `.sigstore.json` bundles and the Grype report.
2. **Decide your gate.** The workflow fails on Critical findings. Lower it to High once your backlog is clean.
3. **Publish the front door.** Generate `security.txt` with `kitcra.securitytxt.generar()`, validate it with
   `validar()`, serve it at `https://your-domain/.well-known/security.txt`, and link your CVD policy from it. Put a
   reminder in your calendar one month before `Expires`.
4. **Name the people.** Reporting owner, deputy, and the CSIRT of your main EU establishment. Write them at the top of
   the runbook. Make sure both people can log into ENISA's Single Reporting Platform.
5. **Start the register.** One row per (vulnerability, component). Every row gets a VEX status. Never write
   `not_affected` without a justification you could explain to a CSIRT.
6. **Run the drill.** Pick an old advisory in one of your dependencies, pretend a customer brought evidence of
   exploitation, start the clock, fill the three drafts, and time yourselves. Do not submit anything.
7. **Book the lawyer conversation** for classification (Annexes III and IV), support period, risk assessment and
   conformity assessment before 11 December 2027.
