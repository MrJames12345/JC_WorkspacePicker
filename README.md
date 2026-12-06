To see current profile number:
- chrome://version/
- Value under "Profile path"

### Browser Window Position and Size
`settings.json`'s `windowOpenGeometry` configures the browser windows launched for every profile opened from `Dashboard.py`:
- **Monitor 1 window**: `{"x": 18, "y": 24, "width": 871, "height": 1639}` (`left=18, top=24, right=889, bottom=1663`)
- **Monitor 2 window**: `{"x": 3090, "y": 24, "width": 2155, "height": 1639}` (`left=3090, top=24, right=5245, bottom=1663`)

### Profile Editing & Missing Workspace Modal
- **Shift + Click** on any profile tile (or press **Shift + Enter** on the matched profile) to open the profile settings modal.
- **Alt + Click** on any profile tile (or press **Alt + Enter** on the matched profile) to launch **only Chrome 2 (Large)**, skipping Chrome 1 (Small) and JC_TheGoodWorkStation.
- If a profile's workspace file or target no longer exists on disk when attempting to open it, the modal opens automatically in **Locate Workspace File** mode with a warning banner, `Locate File...` / `Browse...` / `Folder...` pickers, and a **Save & Open** action.
- Configurable options (all persisted directly to `profiles.json`):
  - **Open JC_TheGoodWorkspace**: Toggle whether to launch JC_TheGoodWorkStation with the profile's workspace/folder.
  - **Workspace File** (`workspaceFile`): Explicit `.code-workspace` file or project folder path with file/folder pickers, clear button, and live on-disk status (leave blank to auto-resolve from Profile Name).
  - **Profile Name** (`name`): Editable profile display/lookup name.
  - **Chrome Command** (`commandChrome`) & **Edge Command** (`commandEdge`): Editable browser launch commands (with `(Active)` highlighted for the browser configured in `settings.json`).
  - **Open Chrome 1 (Small)**: Toggle Monitor 1 browser window. When ticked, displays the list of URL tiles to open on this window, with drag-and-drop reordering (drag `::` handle or tile up/down), a `+` button to add URLs, and `✕` to delete.
  - **Open Chrome 2 (Large)**: Toggle Monitor 2 browser window. When ticked, displays the list of URL tiles to open on this window, with drag-and-drop reordering (drag `::` handle or tile up/down), a `+` button to add URLs, and `✕` to delete.

---

## PickJcProject Dashboard

A simple dashboard to quickly pick and open JC projects in JC_TheGoodWorkStation.

### Usage
Run `PickJcProject.vbs` to launch the dashboard without a console window.
Press `Esc` to close the dashboard.

### Features
- Scans `C:\repo` for all folders starting with `JC_`, excluding any folder names listed in `settings.json`'s `exclusions` array (e.g. `JC_TheGoodResearchStation`, `JC_TheGoodWorkStation`).
- Premium dark theme UI with hover effects.
- Type to search: start typing any characters to filter projects in real-time. Press `Enter` to open the first match, or `Esc` to clear search / exit.
- Automatically positions on the second monitor.
- Opens the `.code-workspace` file if present, otherwise opens the folder.

---

## PickResearch Dashboard

A simple dashboard to quickly pick and open saved research workspaces in `JC_TheGoodResearchStation`.

### Usage
Run `PickResearch.vbs` to launch the dashboard without a console window.
Press `Esc` to close the dashboard.

### Features
- Loads the workspaces saved in `JC_TheGoodResearchStation` (`C:\repo\JC_TheGoodResearchStation\.research-station\dashboard.db`, read-only).
- Dark theme UI with Research Station green hover accents and a footer showing each workspace's Working Folder path on hover.
- Type to search: start typing any characters to filter workspaces in real-time. Press `Enter` to open the first match, or `Esc` to clear search / exit.
- Right-click any tile to open in `JC_TheGoodResearchStation` or open its Working Folder in File Explorer.
- Automatically positions on the second monitor.
- Supports direct CLI launch (e.g., `PickResearch.vbs Visa`).