# Quick Setup Guide

1. **Create your profile repo on GitHub**
   - Make a new **public** repository named exactly `<your-github-username>` (e.g., `octocat/octocat`).

2. **Replace placeholders**
   - Search & replace in `README.md`, `assets/header-dark.svg`, and `assets/header-light.svg`:
     - `YOUR_USERNAME` → your GitHub handle
     - `YOUR_NAME` → your display name
     - `YOUR_LINKEDIN` → your LinkedIn slug
     - `YOUR_EMAIL` → your email address
   - Update the YAML bio & `~/stack` block in `README.md` with your actual info.

3. **Push & run the Pac-Man workflow**
   - Push this folder to the `main` branch of your `<username>/<username>` repo.
   - Go to **Settings → Actions → General → Workflow permissions** and enable **Read and write permissions**.
   - Go to **Actions → Generate Pac-Man Contribution Graph → Run workflow** to generate your first `output` branch SVGs immediately.
   - After that, it updates automatically every day at `00:00 UTC`.
