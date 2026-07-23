# Plan: Add Safari & None Browser + Windows 7/8 Distribution

## Files to Modify

### 1. `accounts/ua_generator.py` — Core generation engine

**Add Windows 7/8 build numbers:**
After `WINDOWS_11_BUILDS` (line ~62), add:
```python
WINDOWS_7_BUILDS = ["6.1.7601"]
WINDOWS_8_BUILDS = ["6.2.9200", "6.3.9600"]
```

**Add "Safari" and "None" to BROWSER_OPTIONS (line ~91):**
```python
BROWSER_OPTIONS = ["Chrome", "Firefox", "Edge", "Opera", "Safari", "None"]
```

**Modify `_generate_windows_ua()` — 20/80 Win7-8 vs Win10-11 distribution:**
- When browser is `"None"` or `"Safari"`, default to `"Chrome"`
- When no custom_builds: 20% chance → pick from Win7+Win8 builds; 80% chance → pick from Win10+Win11 builds
- Custom builds override the 20/80 split completely

**Modify `_generate_one()` — handle None/Safari on Windows:**
- If browser is "None" → set to "Chrome" (so Windows generation has a real browser)
- If browser is "Safari" and os is "Windows" → set to "Chrome" (Safari doesn't exist on Windows)

**Filter "None" from random_all browser choices in `generate_user_agents()`:**
- Change `r_browser = random.choice(BROWSER_OPTIONS)` to filter out "None"

### 2. `templates/user_agent.html` — UI

**Add Safari chip** in `#browser-group` after Opera:
```html
<button class="chip" data-value="Safari"><i class="fa-brands fa-safari"></i> Safari</button>
```

**Add None chip** in `#browser-group` after Safari:
```html
<button class="chip" data-value="None"><i class="fa-solid fa-ban"></i> None</button>
```
