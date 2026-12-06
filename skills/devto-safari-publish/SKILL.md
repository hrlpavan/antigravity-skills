---
name: devto-safari-publish
description: >-
  Publish a Markdown article to dev.to autonomously using Safari and AppleScript
  (osascript). Trigger via /devto-safari-publish or when asked to publish an article
  to dev.to via Safari.
---

# Publish to dev.to via Safari (AppleScript)

Use this skill to publish a Markdown article to **dev.to** using the user's active **Safari** session via `osascript`.

## Steps

1. **Locate or create the Markdown file**:
   - Ensure the article is saved as a `.md` file with YAML frontmatter (`title`, `tags` up to 4 comma-separated tags) or pass `--title` and `--tags` to the script.
2. **Run the bundled publisher script**:
   ```bash
   python3 ~/.gemini/config/skills/devto-safari-publish/scripts/publish_devto_safari.py <path-to-article.md>
   ```
   - Add `--draft` if the user wants to save a draft instead of publishing immediately.
   - Add `--title "..."` or `--tags "tag1,tag2"` to override frontmatter.
3. **Handle prerequisites / errors**:
   - If Safari redirects to `dev.to/users/sign_in`, ask the user to sign in to dev.to in Safari and re-run.
   - If `osascript` reports that JavaScript from Apple Events is disabled, instruct the user to enable **Safari → Develop → Allow JavaScript from Apple Events**.
4. **Report the live URL**:
   - Return the `Published URL:` printed by the script.
