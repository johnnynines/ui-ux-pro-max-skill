# PySide6

Qt Widgets by default (`PySide6.QtWidgets`), not QML. Use QML only in a project that already does.

## Structure

- `QMainWindow` as the shell: menu bar, toolbars, central widget, dock widgets, status bar. Its layout already is the stable desktop shell the skill asks for.
- Commands are `QAction`s, created once and shared by the menu, toolbar and context menu so text, shortcut, icon and enabled state agree everywhere. Use `QKeySequence.StandardKey` (`Save`, `Open`, `Undo`, `Find`, `Preferences`, `Quit`) so each platform gets its own keys; mnemonic `&` in menu titles and labels.
- Context menus: `setContextMenuPolicy(Qt.ContextMenuPolicy.ActionsContextMenu)` with the same actions, or `customContextMenuRequested`.
- Native dialogs: `QFileDialog.getOpenFileName`/`getSaveFileName`/`getExistingDirectory`, `QMessageBox` with explicit button text naming the verb.
- Tray: `QSystemTrayIcon` with a `QMenu`; check `QSystemTrayIcon.isSystemTrayAvailable()` first, since not every Linux desktop has one.
- Remember geometry with `QSettings` (`saveGeometry`/`saveState` and `restoreGeometry`/`restoreState`).

## Layouts

- Always layouts (`QVBoxLayout`, `QHBoxLayout`, `QGridLayout`, `QFormLayout`), never `setGeometry`/absolute positions. `QFormLayout` for settings forms: it follows platform label alignment.
- `QSplitter` for resizable panes; set minimum sizes on its children. `QScrollArea` around only the region that overflows.
- Data views: `QTableView`/`QTreeView`/`QListView` with a model (`QAbstractTableModel`, `QStandardItemModel`), not the `*Widget` convenience classes for anything large. Keyboard navigation and selection come free; do not rebuild them.
- `setMinimumSize` on the main window; set tab order (`QWidget.setTabOrder`) when the layout order is not the task order; `setBuddy` on labels.

## Theming with QSS

- Start from the platform style and palette; follow system light/dark (Qt 6.5+ `QStyleHints.colorScheme()`). Add QSS for brand colour and density, not to repaint every widget.
- One application stylesheet (`app.setStyleSheet(...)`) built from a small token dict, not per-widget `setStyleSheet` calls with literals.
- Guidance and pitfalls for this stack: `python3 ../ui-ux-pro-max/scripts/search.py "<query>" --stack pyside6-qss` (path relative to the skill's base directory; see [the skill](../SKILL.md)).
- Accessibility: `setAccessibleName` on icon-only buttons, visible focus (do not strip `:focus` styling in QSS), status not by colour alone.

## Verify

PySide6 is not installed system-wide. Use the project venv, or `uv` with the test deps on the command line. Tests run headless with Qt's offscreen platform:

```bash
QT_QPA_PLATFORM=offscreen uv run --with pyside6 --with pytest-qt pytest -q
```

(Outside a uv project add `--no-project`.) Write pytest-qt tests that drive the real widgets: `qtbot.addWidget(win)`, `win.show()`, `qtbot.waitExposed(win)`, `qtbot.keyClick`/`qtbot.mouseClick`, then assert on state; trigger shortcuts and menu actions, check focus moves where the task needs it. Save a screenshot for review with `assert win.grab().save(str(tmp_path / "main.png"))` and look at it (the Read tool shows PNGs). The offscreen platform renders with Qt's own font and style, not the desktop's: it proves layout and behaviour, not native look, so say that in the report.

- Where ui-ux-pro-max pyside6-qss data advises card lists over dense tables, the desktop density rules win.
