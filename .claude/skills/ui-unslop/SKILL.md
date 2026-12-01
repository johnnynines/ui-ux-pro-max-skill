---
name: ui-unslop
description: Removes generated-looking code from a diff or files, like comments that restate the code, filler docs, defensive checks for impossible cases, one-caller helpers and vague names, without changing behavior. Use as the last step of any UI or code change, or when asked to clean up, trim comments or remove slop.
---
<!-- Adapted from vercel/ui@b5468c6 (Apache-2.0): .agents/skills/ui-sdk-unslop/SKILL.md. Examples rewritten for Vue/TS, Rust and Python; repo-specific lint steps replaced with the project's own. See ATTRIBUTION.md. -->

# Unslop

Scope is the diff (`git diff` against the base) unless you're given files. Behavior never changes: the same tests pass before and after, and nothing public is renamed.

## What goes

**A comment that says what the next line does.** Delete it. If the line isn't clear without it, rename something.

```vue
<script setup lang="ts">
// Close the dialog when Escape is pressed.
function onKeydown(e: KeyboardEvent) { if (e.key === 'Escape') close() }
</script>
```

**A comment on every declaration.** Most constants, fields and functions need none: the name and the type say what they are. Delete each one that doesn't stop a reader from getting the code wrong.

**A comment that explains the design.** What a value holds, where it's kept, who reads it. The code says that. Keep the one fact it can't show, in a line, or delete the comment.

```ts
// Before
// The color scheme, shown on <html> as a class, which the stylesheet follows.
// It's kept under "theme", the key the site used before, so readers keep what
// they chose.
const colorMode = useStorage('theme', 'light')

// After
// "theme" is the key the site used before, so readers keep their choice.
const colorMode = useStorage('theme', 'light')
```

**A comment longer than three lines.** Cut it to the reason. An explanation that needs more goes in the docs, a test title or the commit message.

**A comment that narrates history or the task.** "Now we", "Updated to", "Fixed the bug where", "As requested". Delete it. Git holds the history.

**A section banner.** `// ---- Helpers ----`, `// State`. Delete it. Split the file if it needs signposts.

**Docs that repeat the name.** `/** The value. */ value`, a Rust `/// Returns the count.` on `fn count`, a Python docstring that restates the signature. Say what the reader can't see: the default, the unit, when it's called, what happens on change.

```rust
// Before
/// Creates a new Parser.
pub fn new(src: &str) -> Parser { ... }

// After
/// Borrows `src`; tokens are produced lazily on `next()`.
pub fn new(src: &str) -> Parser { ... }
```

**A hedge or a sales word in a comment or a doc.** "Robust", "seamless", "comprehensive", "simply", "just", "easily", "ensure", "leverage", "utilize", "note that", "it's important to". Cut the word; if nothing is left, cut the comment.

**A defensive check the types already rule out.** `if (!items) return` on `items: Item[]`, `?? []` on a value that's never undefined, `try` around code that can't throw, `.unwrap_or_default()` on a value that can't be absent. Delete it. Narrow `unknown` at a boundary instead.

```python
# Before
def total(prices: list[float]) -> float:
    if prices is None:
        return 0.0
    return sum(prices)

# After
def total(prices: list[float]) -> float:
    return sum(prices)
```

**A cast or `!` with no reason** (`as Foo`, `!`, `.unwrap()`, `# type: ignore`). Make the type right, or say why in a comment.

**A one-caller helper, or a wrapper that only renames.** Inline it, unless its name explains something the call can't.

**A name that says nothing.** `data`, `result`, `item2`, `handleClick2`, `temp`, `flag`, `isValid2`. Name what it is: `highlightedItem`, `isOpen`, `onTriggerPress`.

**An option nobody passes,** a parameter with one value, a config object for one setting. Delete it.

**Logs, probes and commented-out code.** Delete them.

**In examples, any comment at all.** Only tool directives stay (`eslint-disable`, `@ts-expect-error`, `#[allow(...)]`, `# noqa`).

## What stays

- A comment that says why, in three lines at most: a browser bug and the browser, an APG rule, a trade-off, a link to the spec or test that pins the behavior.
- Docs on every public export. Make them say more; don't delete them.

## Steps

1. List what you'll change, by file, before touching anything.
2. Make the changes.
3. Run the project's own lint, format, typecheck and tests for what you touched, as far as your shell allows (examples: `npm run lint`, `npx nuxt typecheck`, `cargo clippy && cargo test`, `ruff check && pytest`). Check exit codes.
4. Delete each comment left in the diff and reread the code. If it still reads right, leave it deleted.
5. Read the diff once more. Revert any change that doesn't make the code easier to read.
