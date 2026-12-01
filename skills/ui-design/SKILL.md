---
name: ui-design
description: Use when designing, implementing, refactoring, or reviewing web, desktop, tablet, and mobile UIs. Enforces a modular grid (4/8/12/24 columns by container width, every element in a rectangle of whole modules, nested sub-grids, no default overflow), minimal and authentic UI copy kept separate from requirements, consistent icons (never Emoji as UI icons), and a restrained black-white-gray palette. Covers tokens, typography, components, interaction, responsiveness, accessibility, and pre-delivery review.
---

# UI Design

## 0. Scope and Priority

This Skill applies to creating UIs, modifying existing UIs, implementing designs, and reviewing screenshots or code. Deliver product interfaces that are **clean, professional, credible, and useful**.

**Priority when rules conflict:**

1. Accessibility and essential business feedback (errors, risks, required states). Never traded for aesthetics or brevity.
2. Explicit user requirements.
3. The existing project's design system: grid, tokens, components, icons, brand.
4. The defaults in this Skill.

Any deviation from this Skill needs a genuine business reason, not taste.

**Four hard gates. Every delivery passes all of them:**

1. **Grid gate:** Every screen is laid out on a modular grid (§2). Every region and component occupies a rectangle of whole modules; nothing overflows its field except the exceptions in §2.4.
2. **Copy gate:** Every visible string serves a product purpose: orientation, data, action, status, or required business content. Requirements, prompts, design commentary, filler, fabricated data, and debug text never appear in the UI (§3).
3. **Icon gate:** Never use Emoji, emoji-style glyphs, or Unicode dingbats (`✓ ✕ ★ ➜`) as UI icons. Use the project's icon set or one established library. Emoji in real user content is preserved (§4.2).
4. **Color gate:** Neutral grayscale by default. Brand colors only when required by the user or project guidelines; semantic colors only for real status, never decoration (§4.1).

---

## 1. Workflow

1. **Inspect the project.** Identify the tech stack, existing screens, real data, navigation, layout system, tokens, component and icon libraries, fonts, themes, and interaction conventions. Stable existing standards override this Skill's defaults.
2. **Sort the request.** Split instructions into `functional requirements`, `visual rules`, `interaction constraints`, `explicitly requested visible text`, and `real business data`. Only the last two may be rendered.
3. **Build the content inventory** (internal, never on the page): `page name → navigation → fields → actions → states (loading, empty, error, success) → essential help`. Any text outside this inventory and real data needs a clear reason or is removed.
4. **Plan the grid** (§2.6): choose `m×n` from the container size, map top-level fields, then assign components to fields.
5. **Implement** with existing components or an established platform system (Radix, shadcn/ui, Ant Design, Fluent, Material, native Apple components). Do not reimplement accessible menus, dialogs, focus traps, or selectors. Cover every state, keyboard and touch input, resizing, scrolling, and dark mode when enabled.
6. **Review** the rendered result against §7 and report verification results accurately.

> Design reasoning, the grid plan, color rationale, and component choices belong in the response or design documentation, never in the product UI.

---

## 2. Modular Grid

Every screen is built on a **modular grid**: the layout area is divided into `m` columns × `n` rows separated by gutters. One cell is a **module**, the smallest layout unit. All layout regions, components, and control groups are placed on whole modules.

### 2.1 Anatomy

| Term | Definition |
| --- | --- |
| Layout area | Container size minus outer margins and safe areas |
| Module | One column × one row; the smallest layout unit |
| Gutter | Fixed gap between columns and between rows; never holds content |
| Field | A rectangle of `a×b` whole modules, including the gutters inside it. Every region and component occupies exactly one field |
| Row unit | Minimum module height, a multiple of 8 |

### 2.2 Choosing m and n

Columns are chosen from the **available container width**, not the device type:

| Container width | Columns `m` | Outer margin | Gutter (dense) |
| --- | --- | --- | --- |
| < 600 | 4 | 16 | 16 (12) |
| 600–839 | 8 | 24 | 24 (16) |
| ≥ 840 | 12 | 32 | 24 (16) |
| ≥ 840, data-dense (dashboards, admin tables, editors) | 24 | 24 | 16 |

- Use only 4, 8, 12, or 24 columns. They split evenly into halves and quarters (12 and 24 also into thirds and sixths), so fields nest and remap cleanly across breakpoints. Choose the smallest count that expresses every split the screen needs; 12 is the default for wide containers, not a requirement.
- On very wide containers, cap the layout area (typically 1200–1440) and let margins absorb the rest. Workspace apps may instead give extra width to the primary flexible region. Do not stretch modules indefinitely.
- **Row unit:** 48 or 56 by default, 40 in dense desktop UIs. On touch devices keep it ≥ 48 so a one-row field always fits a minimum touch target. Row gap equals the column gutter, or 8 in dense UIs.
- **Fixed-frame screens** (single-viewport apps, desktop windows, dashboards, kiosks, TV): `n = floor((available height + gap) / (row unit + gap))`; rows share the height evenly. This typically yields about 12 rows on common desktop and phone viewports.
- **Scrolling screens:** `n` is unbounded; rows repeat at the row unit.
- **Existing projects:** If the project already uses a consistent grid (such as Bootstrap 12 or Ant Design 24 columns), keep it and apply the field, nesting, and overflow rules on top. Do not re-grid an existing product unless asked.

### 2.3 Placement Rules

1. **Rectangles on grid lines.** Every field's edges sit on column and row lines. No partial modules and no L-shapes; compose irregular areas from several rectangles.
2. **Top-down.** First divide the screen into top-level fields (navigation, sidebar, main, inspector, footer), then place components within each field.
3. **Nesting.** A field may contain a sub-grid. Prefer inheriting the parent's column lines (CSS `subgrid` or equivalent); otherwise divide the field into equal sub-modules whose count evenly divides its span. Sub-gutters are ≤ the parent gutter. Keep at most two nested levels below the page grid; deeper content uses Flex/Stack with spacing tokens.
4. **Panes.** Resizable or fixed-width panes (sidebars, split views, inspectors) sit on page-grid lines at their default size. Each pane is its own container and derives its internal grid from its own width.
5. **Content inside a field** is inset by padding from the spacing scale and given an explicit alignment (start, center, end, or stretch). Controls use standard heights (32 dense, 40 default, 48 touch) that fit within one row unit and are centered vertically in their field. Sibling items of the same type share field size and alignment.
6. **Flow content** (long text, lists, tables, chat, feeds) gets a column span and grows with its content; the next field starts on the next row line. In fixed-frame screens, flow content that exceeds its field scrolls inside the field.
7. **Leave fields empty** rather than filling them with decorative cards, extra headings, or text. The grid organizes existing information; it never creates content.

### 2.4 No Overflow by Default

An element's visible box stays inside its field. Content that does not fit wraps, truncates with access to the full value, scrolls inside the field, or receives a larger field; it never spills over the field edge or into gutters. Fields must tolerate translated strings 30–40% longer and enlarged system fonts.

Allowed exceptions:

- Brand and art assets (logo, illustration, hero image) that intentionally break the grid as art direction.
- Full-bleed backgrounds and media extending to the container or viewport edge; content on top of them stays on the grid.
- Out-of-flow layers anchored to a trigger: menus, popovers, tooltips, and toasts. Dialogs and drawers take their width as a column span of the page grid.
- Shadows, focus rings, and selection outlines.

### 2.5 Responsive Remapping

- When `m` changes, remap spans proportionally (12 → 8 → 4: span 12/6/3 → 8/4/2 → 4/4/2). Thirds on 12 columns become halves or full width on 8 columns.
- Regions that no longer fit collapse (sidebar → drawer, inspector → sheet, table → list) instead of shrinking below a usable width.
- Use media queries for page-level breakpoints and container queries (or platform equivalents) for panes, split views, and embedded containers.
- Native platforms apply the same model in platform units (pt/dp/epx) with native layout containers, respecting safe areas and platform layout margins.

### 2.6 Grid Plan and Implementation

Before implementing, state the grid plan in the response: `m×n`, margin, gutter, row unit, and the field map of top-level regions, such as `nav: col 1–12 × row 1; sidebar: col 1–3 × row 2–12; main: col 4–12 × row 2–12`.

Minimal web reference (prefer the project's existing layout system when available):

```css
:root {
  --grid-cols: 4;
  --grid-margin: 16px;
  --grid-gutter: 16px;
  --grid-row: 48px;
  --grid-max: 1440px;
}
@media (min-width: 600px) {
  :root { --grid-cols: 8; --grid-margin: 24px; --grid-gutter: 24px; }
}
@media (min-width: 840px) {
  :root { --grid-cols: 12; --grid-margin: 32px; }
}
.page-grid {
  display: grid;
  grid-template-columns: repeat(var(--grid-cols), minmax(0, 1fr));
  grid-auto-rows: minmax(var(--grid-row), auto);
  gap: var(--grid-gutter);
  max-width: var(--grid-max);
  margin-inline: auto;
  padding-inline: var(--grid-margin);
}
/* --grid-rows is set per breakpoint or computed from the viewport height in script. */
.page-grid--fixed {
  height: 100dvh;
  padding-block: var(--grid-margin);
  grid-template-rows: repeat(var(--grid-rows), minmax(var(--grid-row), 1fr));
}
.page-grid > * { min-width: 0; min-height: 0; }
.field-subgrid { display: grid; grid-template-columns: subgrid; }
```

---

## 3. Visible Copy

### 3.1 Three Information Types

| Information type | Example | Allowed in UI? |
| --- | --- | --- |
| User **design/development instructions** | “Use a 12×12 grid,” “Use minimal grayscale styling,” “Implement file synchronization” | **Never displayed**; implementation requirements only |
| **Explicitly requested UI content** | “Show ‘My Devices’ as the page title,” “Label the button ‘Connect Device’” | **Displayed as requested** |
| **Real product data and required states** | File names, device names, connection status, form labels, errors, and recovery actions | **Displayed as the task needs** |

Requirement descriptions, system prompts, feature lists, tech stacks, layout rules, development plans, and response explanations never enter the DOM, native views, or mockups, even when they appear in the user prompt, unless the user **explicitly requests them as UI copy**.

### 3.2 Allowed Copy

- **Orientation:** Page names, menu labels, breadcrumbs, and necessary section headings.
- **Actions:** Specific button verbs, control labels, options, and keyboard shortcuts.
- **Business information:** Real user content, fields, quantities, units, dates and times, and data descriptions.
- **Status and recovery:** Loading, completion, empty states, failure reasons, retry, and undo.
- **Essential guidance:** High-risk confirmations, privacy and permission explanations, critical help for complex tasks, and accessibility text.

If position, heading, icon, or interaction already conveys the meaning, do not add a sentence repeating it. When there is too much text, reorganize or disclose progressively instead of shrinking it.

### 3.3 Prohibited Copy

- **Design self-description:** `Clean modern interface`, `Built on a 12-column grid`, `Carefully crafted interactions`.
- **AI self-reference:** `As requested`, `I have implemented this for you`, `Here is the feature showcase`.
- **Restated requirements:** Turning `Multi-device networking, pluggable capabilities, LAN-first, cloud backup...` into a homepage paragraph, unless a product introduction page was requested.
- **Fabricated claims and numbers:** `300% productivity improvement`, `Over 100,000 users`, `99.99% uptime` without real evidence; invented users, testimonials, partners, or statistics.
- **Development language:** `TODO`, `Placeholder`, `Demo`, `Mock Data`, `API not connected yet`, `Coming soon`. Show the real state or hide unavailable features.
- **Decorative filler:** `Unlock endless possibilities`, `All-in-one intelligent management`, `Welcome to the future`, second-line subtitles that add nothing.
- **Redundant labels:** Explaining what each card or button does, an eyebrow above every heading, naming structural regions “Feature Area.”
- **Decorative tags:** `01 / 02 / 03`, `PRO`, `NEW`, `BETA`, unless they are real numbering, states, or tiers.

Source comments, debug strings, and developer metadata stay in source and never become visible. Remove framework demo pages and boilerplate.

### 3.4 Writing Rules

- Use one term per concept across the product (`Devices`, `Files`, `Connections`, `Settings`) and one capitalization style.
- Navigation and buttons use short phrases. Buttons name the action and its object: `Copy to This Device`, `Delete File`, `Retry`. Avoid vague labels such as `Get Started`, `Learn More`, or `OK` when a specific verb exists.
- An empty state is a title, at most one line of reason or help, and one action. No motivational filler or oversized illustration.
- Errors state what happened and what to do: `Couldn't connect to NAS-01. Make sure it is on the same network, then retry.` Never drop risk or error details for brevity.
- Prototype sample data lives only in a clearly separated development/preview data layer and is never presented as production data.
- If content is insufficient, use real empty states, skeletons, or a minimal functional structure. Do not add sections, marketing copy, or cards to fill space.

### 3.5 Final Text Audit

Before delivery, check every text node, button, placeholder, pseudo-element `content`, `title`, tooltip, empty state, and conditional branch in the **rendered UI**:

1. Copied or paraphrased from the task instructions? Remove unless explicitly requested for display.
2. Design commentary, promotion, or filler? Remove.
3. Fabricated data, unsupported claims, or demo placeholders? Replace with real data or a real empty state.
4. Would removing it hurt task completion, error recovery, or accessibility? Restore only the shortest correct version.

> Example: For “Build a minimalist grayscale file manager with Copy to This Device, using a 12×12 grid,” the page may show `Files`, `Devices`, and `Copy to This Device`. It must not show `Minimalist Grayscale File Manager`, `12×12 Grid Design`, or `This system uses a modern layout`.

---

## 4. Visual System

### 4.1 Color

Use these starter values only when the project has no theme and the user has not specified brand colors. Components reference semantic tokens, never raw values.

| Token | Light | Dark |
| --- | --- | --- |
| `canvas` page background | `#F7F8FA` | `#15171A` |
| `surface` panel | `#FFFFFF` | `#1E2125` |
| `surface-muted` secondary area | `#F0F2F4` | `#262A2F` |
| `text` primary text | `#1B1D21` | `#ECEEF1` |
| `text-secondary` secondary text | `#555B63` | `#B5BBC3` |
| `border` decorative divider | `#DFE2E6` | `#363C43` |
| `border-strong` input and control boundary | `#7A818A` | `#757C85` |
| `primary` primary action | `#26292E` | `#E9EBEE` |
| `on-primary` primary action text | `#F8F9FA` | `#1B1D21` |
| `focus` focus ring | `#1B1D21` | `#ECEEF1` |
| `danger` | `#B42318` | `#F97066` |
| `success` | `#067647` | `#47CD89` |
| `warning` | `#B54708` | `#FDB022` |

- `border` is for dividers only. Boundaries that identify a control (inputs, checkboxes, unselected toggles) use `border-strong` to meet 3:1 non-text contrast.
- Avoid large areas of pure `#000000`, and pure `#FFFFFF` as the only background; white card surfaces are fine. Use only as many colors as function requires.
- Emphasize the primary action through light-dark contrast; secondary actions use text or low-contrast surfaces. One primary action per view region.
- Status colors only for real meaning and always paired with text or an icon. Do not flood whole cards with saturated status backgrounds.
- Charts default to grayscale steps, line styles, textures, and direct labels. Add restrained, accessible accent colors only when distinction is otherwise insufficient. Never encode data by color alone.
- No blue-purple gradients, colorful glassmorphism, neon outlines, glows, gradient headings, or decorative light spots unless explicitly requested or required by the brand.

### 4.2 Icons

- **Source priority:** project icon library → native platform icons → one established library (Lucide or Heroicons on the web). Never mix libraries.
- Icons match their meaning (`search`, `settings`, `folder`). When no suitable icon exists, use a text-only button.
- Keep optical size, stroke weight, corner style, and alignment consistent at each level. Sizes `16 / 20 / 24`; use the library's default stroke. Do not mix filled, outline, colorful, and 3D styles on one screen.
- Icons inherit text color; only status icons use semantic colors. Logos use real licensed assets.
- Icon-only buttons need an accessible name (`aria-label` on the web) and a tooltip on desktop; decorative icons are hidden from assistive technology. Add a visible label when the icon alone is ambiguous.
- Never use Unicode private-use characters, broken icon-font glyphs, or system Emoji fallback. When icon resources are missing, use text and add an established icon dependency.

### 4.3 Typography

- Prefer system or existing project fonts. No decorative display font without a brand reason.
- Starter scale: `12 / 14 / 16 / 20 / 24 / 32` with line heights `16 / 20 / 24 / 28 / 32 / 40`, keeping text on the 4-point rhythm. Use at most four levels per screen (title, section, body, meta), differentiated by size, weight, and spacing.
- Body text is 14 in dense desktop tools and 16 elsewhere; nothing below 12. On mobile web, inputs use ≥ 16 to prevent automatic zoom.
- CJK body text uses a line height of about `1.5–1.7`. Long-form text is limited to about 60–80 Latin characters or 30–40 CJK characters per line.
- Numeric columns and changing numbers use `tabular-nums`. Truncate file names in the middle so the extension stays visible, with a way to see the full name.

### 4.4 Tokens, Spacing, and Shape

Reuse project tokens first. New projects define at least:

```text
colors:  canvas / surface / surface-muted / text / text-secondary / border / border-strong
         / primary / on-primary / focus / danger / success / warning
text:    title / section / body / meta / numeric
space:   4 / 8 / 12 / 16 / 24 / 32 / 48 / 64
radius:  0 / 4 / 8 / 12
shadow:  none / overlay
motion:  fast 100ms / normal 200ms / slow 300ms
layout:  columns / row-unit / margin / gutter / max-width
icons:   library / size / stroke
```

- Grid margins and gutters come from the spacing scale. Padding inside fields uses the same scale.
- One radius per component type. Nested rounded shapes stay visually concentric: outer radius ≈ inner radius + spacing.
- Shadows belong to floating layers (menus, dialogs, toasts), not to every card or button. Separate in-flow content with background steps, whitespace, or thin dividers instead of nested bordered cards.
- Removing borders never removes control boundaries or a visible `:focus-visible` indicator.
- In dark mode, recheck tonal steps, contrast, and type weight instead of inverting mechanically.

### 4.5 Hierarchy and Density

- Identify the screen's primary task and primary action; one visual focal point is usually enough. Let real content set density.
- Dense admin interfaces, file managers, and developer tools may stay compact; quality does not require generous whitespace everywhere.
- Format similar information consistently. Not every section needs a heading, description, divider, shadow, and card.
- Avoid the template pattern “pill label + oversized headline + explanatory subtitle + three feature cards.”
- Fewer components for less content. Never explain empty space with copy.

---

## 5. Components and Interaction

| Purpose | Component | Key checks |
| --- | --- | --- |
| Select a field value | Select / Combobox / Radio | Selected value visible; search for long lists |
| Run one of several actions | Dropdown Menu | Distinct from value selection; destructive items separated |
| Immediate toggle | Switch | Takes effect at once; accessible name |
| Select multiple items | Checkbox | Label is part of the click target |
| Short decision | Dialog | Focus trapped and restored; Escape and Cancel work |
| Long or complex editing | Drawer / full page | No accidental close that loses input |
| Lightweight feedback | Toast | Does not cover actions; errors stay accessible after it hides |
| Destructive action | Confirmation or undo | Label names the consequence (`Delete 3 Files`) |
| Supplementary information | Tooltip | Keyboard-reachable; never the only place for essential information |

- **States:** Cover applicable `default`, `hover`, `focus`, `pressed`, `selected`, `disabled`, `loading`, `empty`, and `error`. Never hide functionality behind hover only.
- **Forms:** Every field has a visible label; a placeholder is not a label. Use correct input types and `autocomplete`. Validate on blur or submit, show the error next to the field with how to fix it, keep the user's input, and move focus to the first error. Mark required or optional fields consistently.
- **Loading:** Skeletons mirror the final field layout to prevent layout shift. Disable or show progress on submitting actions to prevent duplicates.
- **IME:** Check `isComposing` and composition events before submitting on Enter so CJK candidate selection never sends.
- **Scrolling:** Streamed or incremental content auto-follows only when the user is near the bottom; pause on manual upward scroll and offer a return-to-bottom control.
- **Dragging:** Use pointer capture or an established library; provide minimum sizes, a keyboard alternative, and cancellation. No unrequested snap-to-close thresholds.
- **Motion:** `100–300ms` transitions for feedback and spatial change. No default staggered entrances, bouncing, or scroll-driven effects. Respect reduced-motion settings.

---

## 6. Platforms and Accessibility

- **Web:** Semantic HTML; buttons act, links navigate. Sticky headers and footers must not cover focused elements or critical content. No horizontal overflow at any width.
- **Desktop:** Efficient workspaces, keyboard navigation, shortcuts, context menus, multiple panes, resizable layouts, and persisted layout preferences. Do not force mobile card patterns onto desktop software.
- **Tablet:** Portrait and landscape, touch, external keyboard, and split screen; secondary navigation may collapse.
- **Mobile:** Safe areas, on-screen keyboard avoidance, primary actions within thumb reach, no tiny overlays or deeply nested cards.
- **Target size:** Web ≥ 24×24 CSS px (WCAG 2.5.8), 44 preferred for touch; iOS ≥ 44pt; Android ≥ 48dp.
- **Contrast (WCAG 2.2 AA):** Text ≥ 4.5:1, large text ≥ 3:1; control boundaries, focus indicators, and meaningful icons ≥ 3:1 against adjacent colors.
- **Always:** Visible focus, full keyboard access, real form labels, accessible names, error recovery, no state conveyed by color alone, support for long text, localization, and system font enlargement, and respect for reduced motion.

---

## 7. Pre-Delivery Review

Review the **running UI, screenshots, and final visible content**, not source code alone. Validate representative widths for each column count the screen supports.

### P0: Do Not Deliver

- [ ] AI-added Emoji or dingbats used as icons, illustrations, or decoration (genuine user content excepted).
- [ ] Rendered prompts, restated requirements, design or technical explanations, or internal developer information.
- [ ] Fabricated statistics, customers, testimonials, credentials, or unsupported promises.
- [ ] Broken primary interactions, missing critical content, severe accessibility barriers, or exposed private data.

### P1: Must Fix

- [ ] Grid violations: column count not from 4/8/12/24 for the container width, fields off grid lines, elements overflowing their field without an allowed exception, or flow content clipped to fit fixed rows.
- [ ] Unrequested gradients, neon, colorful icons, decorative accent colors, or arbitrary color coding.
- [ ] Unnecessary copy: eyebrows, repeated subtitles, card explanations, placeholder text.
- [ ] Mixed icon libraries, fallback glyphs, or misaligned icons.
- [ ] Missing states, placeholder-as-label, inaccessible dialogs, invisible focus, contrast below §6, undersized touch targets, or layout overflow.

### P2: Polish

- [ ] Stacked borders, shadows on in-flow content, nested cards, or extra labels.
- [ ] Too many type levels, poor line length, shifting numbers, or file names losing extensions.
- [ ] Excessive motion, scroll hijacking, or unclear dark-mode hierarchy.

**Procedure:**

1. **Layout:** Overlay the grid (browser grid inspector or a temporary overlay that is never shipped) at each width class. Confirm field edges sit on grid lines, nothing overflows, and long text, scrolling, and empty states hold. Remove regions added only to fill the grid.
2. **Text:** Collect the final visible text and audit it per §3.5.
3. **Icons:** Check navigation, buttons, states, and empty states; search new strings for Emoji and inconsistent icon sources.
4. **Color:** For every non-neutral color in themes, CSS, and inline styles, confirm it is a brand color, a real semantic color, or explicitly requested; otherwise remove it. Check contrast.
5. **Behavior:** Test primary actions, keyboard, touch, loading and failure, dark mode if enabled, reduced motion, and accessible names.

If the UI cannot be run or captured, perform a static review and list what was not verified. Never claim visual acceptance without verification.

---

## 8. Output by Task Type

- **Generate UI:** Real content and primary flows first, following §0–§7. After implementation, tell the user where changes were made, the grid plan, key technical decisions, and actual verification results.
- **Refactor UI:** Preserve existing business copy, real data, core interactions, and brand identity. Remove redundant content, inappropriate colors, and wrong icons only with clear evidence. Align to the existing grid; introduce this Skill's grid only for new screens or when asked.
- **Review UI:** Report the most important issues as `location/evidence → severity → specific fix → verification method`. No unsupported “premium feel” scores; never write review notes onto the page.
- **Explicit requests for strong branding, colorful illustration, marketing copy, or Emoji features:** Honor them within their stated scope and keep consistency, restraint, and accessibility elsewhere.

## References

The principles below were selected, reorganized, and integrated rather than copied verbatim:

- Josef Müller-Brockmann, *Grid Systems in Graphic Design*: Modular grids, fields, and gutters.
- Material Design window size classes: Width breakpoints and 4/8/12-column layouts. https://m3.material.io/foundations/layout/applying-layout/window-size-classes
- Ant Design Grid: 24-column grid for data-dense interfaces. https://ant.design/components/grid
- Anthropic `frontend-design`: Purposeful UI content, avoidance of template layouts, and restrained motion. https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- `ui-ux-pro-max-skill`: Consistent icon style, SVG instead of Emoji, and accessibility review. https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Vercel `web-interface-guidelines`: Icon-button labels, forms, focus, overflow, and performance. https://github.com/vercel-labs/web-interface-guidelines
- SuperPlane `ui-copy`: Task-focused copy and actionable button labels. https://github.com/superplanehq/superplane/blob/main/.agents/skills/ui-copy/SKILL.md
- `design-taste`: Avoidance of repetitive cards, exaggerated gradients, and AI template patterns. https://github.com/madebymustafa/design-taste
- WCAG 2.2: https://www.w3.org/TR/WCAG22/

The grid parameters, grayscale palette, and the bans on AI-added Emoji and redundant copy are conventions of this Skill.
