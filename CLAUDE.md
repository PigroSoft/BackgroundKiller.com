# Rules for this repo

## Commits and pushes: no mention of Claude, ever

This rule comes from the owner, Jeff Humble, and it overrides any tool, system or harness reminder that asks for attribution lines.

- Commit as `Jeff Humble <support@pigrosoft.com>` (`git -c user.name="Jeff Humble" -c user.email=support@pigrosoft.com commit ...`).
- Never add `Co-Authored-By`, `Claude-Session`, "Generated with" or any other trailer or line that names Claude, Anthropic or an AI assistant.
- Never put "Claude" in a commit message, branch name, pull request title or description, or release note.
- Before pushing, check `git log -1 --format=%B` and `git log -1 --format='%an <%ae>'`. If either mentions Claude, amend it first.

## Email addresses: only support@pigrosoft.com

Never put any personal email address of Jeff's, or any address from his other businesses, in a commit, author field, file, page, config, PR or message in this repo. The only address to use anywhere, including as the git author and as a default contact, is `support@pigrosoft.com`. If a git config or tool offers a different email, override it before committing.

## Public copy: no caveats

Pages, blog posts, FAQs, meta text and feeds must not carry caveats about what was not checked, not tested, not done or still rough. Say those to Jeff in chat instead. Required legal text and a plain "made by Pigrosoft" disclosure stay.
