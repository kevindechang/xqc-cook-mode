# Installing xqc-mega-cook on Google Antigravity (`agy`)

## Recommended: CLI Plugin Install

```bash
agy plugin install https://github.com/kevindechang/xqc-cook-mode
```

## Validate Locally

```bash
agy plugin validate .
```

## Manual Clone (Global or Workspace)

- **Global:**
  ```bash
  git clone https://github.com/kevindechang/xqc-cook-mode.git ~/.gemini/config/plugins/xqc-mega-cook
  ```
- **Workspace-only:**
  ```bash
  git clone https://github.com/kevindechang/xqc-cook-mode.git .agents/plugins/xqc-mega-cook
  ```

Antigravity auto-discovers `skills/xqc-mega-cook/SKILL.md` from the plugin root.
