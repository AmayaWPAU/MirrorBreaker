# 🪞 MirrorBreaker

> **Understand the attack. Break the mirror. Protect the session.**

MirrorBreaker is a dual-component cybersecurity research project that explores
Adversary-in-the-Middle (AiTM) and Browser-in-the-Middle (BitM) attacks from
both sides — building a controlled educational attack lab, then building a
browser extension that detects the artifacts those attacks leave behind.

Built as an undergraduate cybersecurity research project.

---

## ⚠️ Legal & Ethical Disclaimer

This project is strictly for **educational and research purposes only**.

- The attack lab (`/lab`) must be run **entirely on local, air-gapped infrastructure**
- Never point any component of this project at real websites or real users
- Never deploy the reverse proxy outside your own controlled lab environment
- The browser extension (`/extension`) is a **defensive tool** — it detects attacks, it does not perform them
- The author is not responsible for any misuse of this material

By using this project you agree to use it only in environments you own or have
explicit written permission to test.

---

## What Is This Project?

Modern phishing attacks have evolved far beyond static credential-harvesting
pages. Adversary-in-the-Middle (AiTM) attacks use a reverse proxy to sit
between the victim and the real website — forwarding real traffic, capturing
session cookies, and bypassing Multi-Factor Authentication entirely even after
the victim successfully completes it.

Browser-in-the-Middle (BitM) takes this further by using a real, controlled
browser instance (via Puppeteer or Playwright) as the proxy rather than a raw
HTTP relay — making detection even harder.

MirrorBreaker builds all three layers of understanding:

1. **The attack** — a working, self-contained AiTM lab you run locally
2. **The artifacts** — a signal recorder showing exactly what the attack leaks
3. **The defense** — a browser extension that catches those artifacts in real time

---

## Repository Structure

\`\`\`
mirrorbreaker/
├── lab/
│   ├── target/          # Mock target website (Phase 1 — DONE)
│   ├── proxy/            # Reverse proxy (Phase 2)
│   └── dashboard/         # Attack dashboard (Phase 3)
├── extension/            # Detection browser extension (Phase 5)
├── docs/
├── README.md
└── LICENSE
\`\`\`

---

## Roadmap

- [x] Phase 1: Mock target site with TOTP MFA
- [ ] Phase 2: Reverse proxy
- [ ] Phase 3: Attack dashboard + session replay
- [ ] Phase 4: Signal recorder
- [ ] Phase 5: Browser detection extension
- [ ] Phase 6: Testing against lab, tuning, writeup

---

## License

MIT License — see `LICENSE` for details.

This project is provided for educational purposes. The author takes no
responsibility for any use of this material outside of controlled, authorized
research environments.

---

<div align="center">

**MirrorBreaker** — Built by AmayaWPAU

*Undergraduate Cybersecurity Research Project*

</div>