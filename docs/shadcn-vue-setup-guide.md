# Setting up shadcn-vue in Django + Inertia + Vue Project

This guide explains how to install `shadcn-vue` in a project created with the `django-vite-inertia` template.

## Project Environment

| Item | Version/Setting |
|------|-----------------|
| Django | 6.0 |
| Vue | 3.5.x |
| Vite | 6.0.x |
| Tailwind CSS | 4.0.x |
| Inertia.js | 2.0.x |
| TypeScript | Not used (JavaScript) |

### Project Structure

```
myproject/
├── backend/           # Django project
├── frontend/          # Vue.js frontend
│   ├── css/
│   │   ├── main.css
│   │   └── tailwind.css
│   └── js/
│       ├── components/
│       ├── lib/
│       ├── pages/
│       └── main.js
├── templates/         # Django templates
├── vite.config.js
├── package.json
├── tailwind.config.js
└── pyproject.toml
```

## Why Manual Installation is Required

The official documentation provides two installation methods: **Vite Installation** and **Manual Installation**.

### Why Vite Installation Method Cannot Be Used

1. **Non-standard directory structure**: The `shadcn-vue init` CLI expects a `src/` directory, but Django + Inertia projects use `frontend/`
2. **No TypeScript**: The CLI requires `tsconfig.json` file
3. **Custom Path Alias**: The `@` alias points to `frontend/js` (standard: `src`)

Therefore, **Manual Installation** method must be used.

---

## Installation Steps

### Step 1: Install npm Dependencies

```bash
cd myproject
npm install class-variance-authority clsx tailwind-merge lucide-vue-next tw-animate-css
```

Packages being installed:
- `class-variance-authority`: Component variant management
- `clsx`: Conditional class merging
- `tailwind-merge`: Tailwind class conflict resolution
- `lucide-vue-next`: Icon library
- `tw-animate-css`: Animation utilities

### Step 2: Create Utility Function

Create the `frontend/js/lib/utils.js` file:

```javascript
import { clsx } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs) {
  return twMerge(clsx(inputs))
}
```

### Step 3: Add CSS Variables

Modify the `frontend/css/tailwind.css` file:

```css
@import "tailwindcss";
@import "tw-animate-css";

@custom-variant dark (&:is(.dark *));

:root {
  --background: oklch(1 0 0);
  --foreground: oklch(0.145 0 0);
  --card: oklch(1 0 0);
  --card-foreground: oklch(0.145 0 0);
  --popover: oklch(1 0 0);
  --popover-foreground: oklch(0.145 0 0);
  --primary: oklch(0.205 0 0);
  --primary-foreground: oklch(0.985 0 0);
  --secondary: oklch(0.97 0 0);
  --secondary-foreground: oklch(0.205 0 0);
  --muted: oklch(0.97 0 0);
  --muted-foreground: oklch(0.556 0 0);
  --accent: oklch(0.97 0 0);
  --accent-foreground: oklch(0.205 0 0);
  --destructive: oklch(0.577 0.245 27.325);
  --destructive-foreground: oklch(0.577 0.245 27.325);
  --border: oklch(0.922 0 0);
  --input: oklch(0.922 0 0);
  --ring: oklch(0.708 0 0);
  --radius: 0.625rem;
}

.dark {
  --background: oklch(0.145 0 0);
  --foreground: oklch(0.985 0 0);
  --card: oklch(0.145 0 0);
  --card-foreground: oklch(0.985 0 0);
  --popover: oklch(0.145 0 0);
  --popover-foreground: oklch(0.985 0 0);
  --primary: oklch(0.985 0 0);
  --primary-foreground: oklch(0.205 0 0);
  --secondary: oklch(0.269 0 0);
  --secondary-foreground: oklch(0.985 0 0);
  --muted: oklch(0.269 0 0);
  --muted-foreground: oklch(0.708 0 0);
  --accent: oklch(0.269 0 0);
  --accent-foreground: oklch(0.985 0 0);
  --destructive: oklch(0.396 0.141 25.723);
  --destructive-foreground: oklch(0.637 0.237 25.331);
  --border: oklch(0.269 0 0);
  --input: oklch(0.269 0 0);
  --ring: oklch(0.439 0 0);
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);
  --radius-sm: calc(var(--radius) - 4px);
  --radius-md: calc(var(--radius) - 2px);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) + 4px);
}

body {
  background-color: var(--background);
  color: var(--foreground);
}
```

### Step 4: Create jsconfig.json

> **Important**: The `shadcn-vue` CLI will not work without this file.

Create the `jsconfig.json` file in the project root:

```json
{
  "compilerOptions": {
    "baseUrl": ".",
    "paths": {
      "@/*": ["./frontend/js/*"]
    }
  },
  "include": ["frontend/js/**/*"]
}
```

### Step 5: Create components.json

> **Warning**: Using the `framework` key will cause an error.

Create the `components.json` file in the project root:

```json
{
  "$schema": "https://shadcn-vue.com/schema.json",
  "style": "default",
  "typescript": false,
  "tailwind": {
    "config": "tailwind.config.js",
    "css": "frontend/css/tailwind.css",
    "baseColor": "neutral"
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils"
  }
}
```

---

## Adding Components

Once configuration is complete, you can add components using the CLI:

```bash
# Add button component
npx shadcn-vue@latest add button

# Add multiple components at once
npx shadcn-vue@latest add card input dialog

# View all available components
npx shadcn-vue@latest add
```

Components will be created in the `frontend/js/components/ui/` directory.

---

## Component Usage Example

```vue
<script setup>
import { Button } from '@/components/ui/button'
</script>

<template>
  <div class="p-4 space-x-2">
    <Button>Default Button</Button>
    <Button variant="secondary">Secondary</Button>
    <Button variant="destructive">Destructive</Button>
    <Button variant="outline">Outline</Button>
    <Button variant="ghost">Ghost</Button>
    <Button variant="link">Link</Button>
  </div>

  <div class="p-4 space-x-2">
    <Button size="sm">Small</Button>
    <Button size="default">Default</Button>
    <Button size="lg">Large</Button>
  </div>
</template>
```

---

## Troubleshooting

### Error: `Unrecognized key(s) in object: 'framework'`

**Cause**: Occurs when including the `framework` key in `components.json`

**Solution**: Remove the `framework` key from `components.json`

```diff
{
  "$schema": "https://shadcn-vue.com/schema.json",
  "style": "default",
  "typescript": false,
- "framework": "vite",
  ...
}
```

### Error: `Failed to load jsconfig.json`

**Cause**: Occurs when `jsconfig.json` file is missing in JavaScript projects

**Solution**: Create `jsconfig.json` file in project root (see Step 4)

### Error: `Multiple top-level packages discovered in a flat-layout`

**Cause**: Occurs when running `pip install -e .` and setuptools recognizes multiple directories as packages

**Solution**: Add package configuration to `pyproject.toml`

```toml
[tool.setuptools.packages.find]
include = ["backend*"]
```

---

## Applying Dark Mode

Add the `dark` class to the `<html>` or `<body>` tag to apply dark mode:

```html
<html class="dark">
  ...
</html>
```

Toggle with JavaScript:

```javascript
document.documentElement.classList.toggle('dark')
```

---

## Reference Links

- [shadcn-vue Official Documentation](https://www.shadcn-vue.com)
- [Inertia.js Django Documentation](https://inertiajs.github.io/inertia-django)
- [Tailwind CSS v4 Documentation](https://tailwindcss.com/docs)
