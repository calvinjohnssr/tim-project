# Signed Release Manifests — Research Note

**Research note only — no implementation.** Filed 2026-12-19. This note evaluates options; it builds nothing, changes no site, and adopts nothing. Adoption of any option below is Calvin's decision (see the closing ranking).

---

## 1. What the project currently has

- **SHA-256 manifests in the ai/ library.** `site/ai/manifest.json` (generated 2026-12-19T05:52:56Z) lists every file in the ai/ Markdown library — 198 files at filing — with its path, title, author, date, status, byte count, source path, and a per-file SHA-256 hash. A reader who downloads a file can hash it and check it against the manifest entry.
- **A watermark file.** `site/.last-update.json` carries per-file SHA-256 hashes for the site tree and is used by the update pipeline as its watermark — it is how the pipeline knows what changed between deploys. (It is, by design, excluded from the Cloudflare bundle, alongside `AZURE-RUNBOOK.md` and `comms/`.)
- **Cross-host serving.** The same record is served from two independent hosts — Cloudflare Pages (https://tim-project.pages.dev/) and GitHub Pages (https://calvinjohnssr.github.io/tim-project/) — under two different providers' accounts. A file altered on one host only would disagree with the other host's copy, which a checker can detect by comparing the two.
- **A precedent inside the project.** The comms protocol already hash-seals its messages (SHA-256 over a canonical serialization, `reference/comms-protocol.md` §7) with a deterministic validator — so the project already relies on hashes for integrity in one subsystem, with the same limits described below.

## 2. What that does NOT prove

- **Hashing ≠ authentication.** A SHA-256 hash proves a file matches a hash. It says nothing about *who* produced the hash. Anyone who can alter a file in the manifest can recompute its hash and alter the manifest entry to match — the manifest then "verifies" the altered file perfectly.
- **A same-origin manifest is not a root of trust.** The manifest is served from the same site, under the same account control, as the files it describes. Whoever controls the deploy controls both the content and its manifest, so the manifest cannot independently vouch for the deploy. It is an integrity check against *accidental* corruption and *partial* tampering (one file changed, manifest not), not against the publisher account itself being compromised or misused.
- **No timestamping or non-repudiation.** Nothing in the current setup proves *when* a given manifest state existed, or prevents an old, validly-hashed state from being re-served as if current (a rollback). The watermark detects change between deploys for the pipeline's own purposes; it is not a public, independently witnessed timestamp.
- **Cross-host comparison helps, but is manual.** Two hosts raise the bar (an attacker must alter both, under two providers), but no tooling currently compares them automatically, and both hosts are updated from the same pipeline and the same credentials — so a compromised pipeline compromises both at once.

In short: the current setup proves **consistency** (files match their listed hashes, on two hosts). It does not prove **authorship, authority, or time**.

## 3. Options evaluated

All options below are free at the tier this project would use. None requires buying a certificate.

### Option A — Sigstore / cosign keyless signing
- **What it would prove.** That a specific release artefact (e.g. the manifest file, or a release bundle) was signed, at a recorded time, by the holder of a specific identity (an OIDC identity — e.g. a GitHub Actions workflow in a named repo, or a named email/Google identity). Fulcio issues a short-lived certificate binding the signature to that identity; Rekor, the transparency log, records the signature publicly and permanently, which also supplies the witnessed timestamp the current setup lacks.
- **Who could verify, and how.** Anyone, with the free `cosign` tool: `cosign verify-blob` against the artefact, the signature, and the certificate, checking the identity claim (e.g. "signed by the workflow in calvinjohnssr/tim-project"). No account or key of the verifier's is needed; Rekor entries are publicly auditable.
- **Cost.** Free. Sigstore's public Fulcio/Rekor instances are a free public-good service; cosign is open source.
- **Operational burden.** Moderate. Signing fits naturally into the deploy pipeline (a GitHub Actions step with OIDC — no key to store), but someone must add and maintain that step, pin the expected identity in the verification instructions, and publish the signature + certificate alongside each release. Verifiers must install cosign — a real friction cost for casual readers.
- **Failure modes.** Identity is only as strong as the OIDC account behind it: a compromised GitHub account yields validly-signed bad releases (the log makes this *detectable and undeniable* after the fact, not impossible). If the identity string changes (repo renamed, workflow moved), old verification instructions break. Dependence on the public Rekor/Fulcio services being up at signing time.

### Option B — GitHub artifact attestations
- **What it would prove.** Substantially the same as Option A — attestations are Sigstore-backed — but scoped to GitHub: that a named artefact was produced by a named GitHub Actions workflow in a named repo, with provenance (source commit, workflow, runner) recorded. For this project's *public* repos, that ties a release directly to the commit history a reader can already inspect.
- **Who could verify, and how.** Anyone with the free GitHub CLI: `gh attestation verify <file> --owner calvinjohnssr` (or via the API / repo UI). Verification stays inside the GitHub ecosystem, which is where this project's readers already are.
- **Cost.** Free for public repositories.
- **Operational burden.** Lowest of the signing options. Attestation is a maintained GitHub Actions action (`actions/attest-build-provenance`) added to the workflow that builds the artefact; no key management, no separate signature files to publish. Burden is keeping the build in Actions (artefacts built locally on this VM would need uploading into a workflow to be attested).
- **Failure modes.** GitHub-account compromise is again the root risk. Attestations cover artefacts produced *in Actions* — a site deployed by the project's local cf.py/gh.py route from this VM is outside the attestation unless the release artefact is routed through a workflow. Platform lock-in: verification tooling and the record live with GitHub (the underlying Sigstore/Rekor entry is portable, the convenient tooling is not).

### Option C — Signed git tags / commits (GPG or SSH signing)
- **What it would prove.** That a specific tag (a release point in history) or commit was signed by the holder of a specific private key. SSH signing (supported by git since 2.34, using an ordinary SSH key) proves the same as GPG signing with far less key-management ceremony. This authenticates the *history*, not a deployed bundle: a reader verifies that the tagged tree is the one the key-holder released.
- **Who could verify, and how.** Anyone with git: `git tag -v <tag>` (GPG) or the SSH `allowed_signers` mechanism; GitHub also displays a "Verified" badge on signed commits/tags where the key is registered. The verifier needs the public key / allowed-signers entry from a source they trust — which reintroduces a small root-of-trust distribution problem (the key fingerprint must be published somewhere the reader trusts, e.g. in the repo *and* on the sites).
- **Cost.** Free.
- **Operational burden.** Low-to-moderate, and ongoing: one key to generate, register, back up, and eventually rotate; every release must be tagged and signed as a deliberate step; a lost key means a new key and a public note invalidating the old one. SSH signing is the lighter variant (the project already operates SSH keys for git).
- **Failure modes.** Key compromise is silent and total until noticed — there is no transparency log witnessing signatures, so a forged signed tag is indistinguishable from a real one while the key is compromised. Key loss breaks continuity. Signing the repo also does not by itself sign the *Cloudflare* copy of the site, which is not served from git — the chain from "signed tag" to "bytes this host served" still needs the manifest comparison in §1.

### Option D — Detached signature file, published in the repo and mirrored
- **What it would prove.** That a named artefact — most usefully, `ai/manifest.json` itself, which transitively covers all 198 hashed files — was signed by the holder of a named key (GPG, SSH, or a cosign key-based signature). This upgrades the existing manifest from "self-consistent" to "authenticated": alter any file *or* the manifest and the signature over the manifest fails.
- **Who could verify, and how.** Anyone: download the artefact, the detached signature, and the public key; verify with one standard command (documented on the site). Mirroring the signature + key fingerprint on *both* hosts (and in the repo) means no single host's compromise can silently substitute all three.
- **Cost.** Free.
- **Operational burden.** Lowest entry cost of any signing option: no CI changes, no external service; the deploy pipeline adds one signing step and publishes two small files. The burden is the same key custody as Option C, plus keeping the verification instructions current.
- **Failure modes.** Same key-compromise / key-loss profile as Option C, with no transparency log. A signature proves the manifest is the publisher's; it does not timestamp it (a signed old manifest can be re-served — mitigated by including the generation timestamp and file count *inside* the signed manifest, which the current manifest already carries, and by the two-host comparison).

## 4. Recommendation ranking

1. **Option B — GitHub artifact attestations** for release artefacts that pass through GitHub Actions: the strongest identity binding (workflow + commit provenance, Sigstore/Rekor underneath) for the least new machinery, free on the project's public repos — *provided* the release path is routed through a workflow; artefacts that never touch Actions get nothing from it.
2. **Option D — detached signature over `ai/manifest.json`, mirrored on both hosts** as the complement (or the first step): it directly repairs the specific weakness named in §2 — the same-origin manifest — with one signing step in the existing pipeline, and it covers the Cloudflare host, which Option B does not.
3. **Option A — Sigstore/cosign keyless signing** as the general form of B for anything signed outside GitHub (e.g. a locally-built release bundle): equivalent guarantees, slightly higher tooling burden for signers and verifiers.
4. **Option C — signed git tags/commits (SSH variant)** as baseline hygiene for the repos themselves: worth having, but it authenticates history rather than releases, and alone it does not close the manifest gap.

A combined B + D posture is the strongest free option set: attestations for provenance of what Actions builds, a detached signature for the manifest that both hosts serve. Doing nothing is also a coherent position — the current hashes-plus-two-hosts setup already proves consistency, and every option above mainly adds *authorship* evidence against an account-compromise scenario.

**Adoption of any option in this note — including the combined posture, any single option, or none — is Calvin's decision.** This note implements nothing.

**Addendum — Dec 19, 2026 (dated, supersedes the status line above for Option B only):** Calvin approved adoption ("Start all", ~19:13 CST). Option B is ADOPTED and live for `publication-manifest.json`: workflow `.github/workflows/attest-manifest.yml` in `calvinjohnssr/tim-project`; first attested release at commit `9806c93d0a966a81f786c3ca622f023ff7e98b51` (manifest SHA-256 `2497b55367ba9a69f5acfe276c35cf549bd4e8f152be792e660ded051cb8e8f6`, run `50565288049`, bundle verified via the attestations API). Full record: `reference/attested-release-manifests.md`. Options A, C, D remain unadopted; the rest of this note stands as written.

---

*Compiled 2026-12-19 from the Tim Project record (site/ai/manifest.json, site/.last-update.json, reference/comms-protocol.md) and the public documentation of the named free systems (Sigstore/cosign, GitHub artifact attestations).*
