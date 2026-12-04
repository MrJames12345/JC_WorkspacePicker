#!/usr/bin/env python
# PickResearch.py - Dashboard to select and open JC_TheGoodResearchStation workspaces

import os
import sys
import tkinter as tk
import utils

logger = utils.setup_logger(__file__)
logger.info("Starting Pick Research...")

# Constants
TITLE = "Pick Research"
COLUMNS = 3
PADDING_X = 10
PADDING_Y = 10
BTN_WIDTH = 25
BTN_HEIGHT = 2
DEFAULT_BG = "#333333"
HOVER_BG = "#3f7a42"
ACCENT_BG = "#3f7a42"
ACCENT_HOVER_BG = "#519554"
root = None

# Get the script directory
if getattr(sys, "frozen", False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

os.chdir(base_path)
logger.info(f"Base path and CWD: {base_path}")


def get_research_workspaces():
    """Load workspaces available in JC_TheGoodResearchStation."""
    return utils.load_research_station_workspaces()


def open_workspace(workspace_target=None):
    """Open the selected workspace (or Research Station's picker when None) in JC_TheGoodResearchStation."""
    try:
        if isinstance(workspace_target, dict):
            target = workspace_target.get("name") or workspace_target.get("working_folder") or None
        else:
            target = workspace_target

        logger.info(f"open_workspace called: target={target!r}")
        if utils.launch_jc_thegoodresearchstation(target):
            logger.info("JC_TheGoodResearchStation launched, closing window")
            if root:
                root.destroy()
        else:
            logger.warn(f"Failed to launch JC_TheGoodResearchStation for target: {target!r}")
    except Exception as e:
        logger.error(f"Error opening research workspace: {e}")
        print(f"Error opening research workspace: {e}")


def open_working_folder_in_explorer(folder_path):
    """Open a workspace's Working Folder in Windows File Explorer."""
    try:
        if folder_path and os.path.isdir(folder_path):
            logger.info(f"Opening Working Folder in File Explorer: {folder_path}")
            os.startfile(folder_path)
        else:
            logger.warn(f"Working Folder does not exist on disk: {folder_path!r}")
    except Exception as e:
        logger.error(f"Error opening folder in Explorer: {e}")


def create_dashboard():
    global root
    logger.info("Creating Pick Research Tkinter window...")
    root = tk.Tk()
    utils.install_tk_exception_handler(root, logger)
    utils.attach_event_logger(root, logger)
    root.title(TITLE)
    root.configure(bg="#262626")
    root.resizable(True, True)
    root.minsize(480, 180)

    # Set JC_TheGoodResearchStation window icon if available
    if os.path.exists(utils.RESEARCH_STATION_ICON_PATH):
        try:
            root.iconbitmap(utils.RESEARCH_STATION_ICON_PATH)
        except Exception as icon_err:
            logger.warn(f"Could not set Research Station icon: {icon_err}")

    # Main frame
    main_frame = tk.Frame(root, padx=20, pady=20, bg="#262626")
    main_frame.pack(fill=tk.BOTH, expand=True)

    # Header bar with title centered (fixed height so title/search swap does not shift grid)
    HEADER_HEIGHT = 48
    header_frame = tk.Frame(main_frame, bg="#262626", height=HEADER_HEIGHT)
    header_frame.pack(fill=tk.X, pady=(0, 10))
    header_frame.pack_propagate(False)

    list_header = tk.Label(
        header_frame,
        text="Select Research Workspace",
        font=("Segoe UI", 14, "bold"),
        fg="white",
        bg="#262626",
        cursor="hand2",
    )
    list_header.place(relx=0.5, rely=0.5, anchor="center")

    search_entry = tk.Entry(
        header_frame,
        font=("Segoe UI", 14, "bold"),
        fg="white",
        bg="#262626",
        insertbackground="white",
        relief=tk.FLAT,
        highlightthickness=0,
        bd=0,
        justify=tk.CENTER,
    )

    # Grid frame
    grid_frame = tk.Frame(main_frame, bg="#262626")
    grid_frame.pack(fill=tk.BOTH, expand=True)

    # Subtle fixed-height footer showing hovered workspace's Working Folder path
    footer_frame = tk.Frame(main_frame, bg="#262626", height=24)
    footer_frame.pack(fill=tk.X, pady=(10, 0))
    footer_frame.pack_propagate(False)

    path_label = tk.Label(
        footer_frame,
        text="",
        font=("Segoe UI", 9),
        fg="#888888",
        bg="#262626",
        anchor="center",
    )
    path_label.pack(fill=tk.BOTH, expand=True)

    all_workspaces = get_research_workspaces()
    matching_workspaces = []
    search_state = {"mode": False, "query": ""}
    col_count = min(COLUMNS, len(all_workspaces)) if all_workspaces else 1
    for c in range(col_count):
        grid_frame.grid_columnconfigure(c, weight=1, uniform="tile")

    def _default_footer_text():
        if search_state["mode"] and matching_workspaces:
            return matching_workspaces[0].get("working_folder", "")
        return ""

    def populate_grid():
        nonlocal matching_workspaces
        for child in grid_frame.winfo_children():
            child.destroy()

        query = (search_state["query"] or "").strip().lower()
        matching = []
        for ws in all_workspaces:
            name = ws["name"]
            if query:
                raw_name = name.lower()
                display_name = utils.split_camel_case(name.replace("_", " ")).lower()
                clean_name = name.replace("_", "").lower()
                if query not in raw_name and query not in display_name and query not in clean_name:
                    continue
            matching.append(ws)

        matching_workspaces = matching
        path_label.config(text=_default_footer_text())

        if not all_workspaces:
            empty_frame = tk.Frame(grid_frame, bg="#262626")
            empty_frame.grid(row=0, column=0, columnspan=col_count, pady=24)

            no_ws = tk.Label(
                empty_frame,
                text="No research workspaces found",
                font=("Segoe UI", 11),
                fg="#888888",
                bg="#262626",
            )
            no_ws.pack(pady=(0, 14))

            open_btn = tk.Button(
                empty_frame,
                text="Open JC_TheGoodResearchStation",
                width=30,
                height=BTN_HEIGHT,
                bg=ACCENT_BG,
                fg="white",
                activebackground=ACCENT_HOVER_BG,
                activeforeground="white",
                relief=tk.FLAT,
                cursor="hand2",
                font=("Segoe UI", 10, "bold"),
                command=lambda: open_workspace(None),
            )
            open_btn.pack()
            open_btn.bind("<Enter>", lambda e, b=open_btn: b.config(bg=ACCENT_HOVER_BG))
            open_btn.bind("<Leave>", lambda e, b=open_btn: b.config(bg=ACCENT_BG))
            return

        if not matching:
            no_matches = tk.Label(
                grid_frame,
                text="No matching workspaces",
                font=("Segoe UI", 11),
                fg="#888888",
                bg="#262626",
            )
            no_matches.grid(row=0, column=0, columnspan=col_count, pady=40)
            return

        for i, ws in enumerate(matching):
            row = i // col_count
            col = i % col_count
            ws_name = ws["name"]
            working_folder = ws.get("working_folder", "")

            btn = tk.Button(
                grid_frame,
                text=ws_name,
                width=BTN_WIDTH,
                height=BTN_HEIGHT,
                bg=DEFAULT_BG,
                fg="white",
                activebackground=HOVER_BG,
                activeforeground="white",
                relief=tk.FLAT,
                cursor="hand2",
                font=("Segoe UI", 10, "bold"),
            )
            btn.grid(row=row, column=col, padx=PADDING_X, pady=PADDING_Y)

            def on_click(e, w=ws):
                logger.info(f"Tile click: workspace='{w['name']}'")
                open_workspace(w)
                return "break"

            def on_right_click(e, w=ws):
                menu = tk.Menu(
                    root,
                    tearoff=0,
                    bg="#2E2E2E",
                    fg="white",
                    activebackground="#3f7a42",
                    activeforeground="white",
                    font=("Segoe UI", 9, "bold"),
                )
                menu.add_command(
                    label="Open in JC_TheGoodResearchStation",
                    command=lambda item=w: open_workspace(item),
                )
                wf = w.get("working_folder", "")
                if wf and os.path.isdir(wf):
                    menu.add_command(
                        label="Open Folder in File Explorer",
                        command=lambda path=wf: open_working_folder_in_explorer(path),
                    )
                try:
                    menu.tk_popup(e.x_root, e.y_root)
                finally:
                    menu.grab_release()
                return "break"

            btn.bind("<Button-1>", on_click)
            btn.bind("<Button-3>", on_right_click)

            def on_enter(e, b=btn, wf=working_folder):
                b.config(bg=HOVER_BG)
                path_label.config(text=wf)

            def on_leave(e, b=btn):
                b.config(bg=DEFAULT_BG)
                path_label.config(text=_default_footer_text())

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

    def _enter_search_mode():
        if search_state["mode"]:
            search_entry.focus_set()
            search_entry.selection_range(0, tk.END)
            return
        search_state["mode"] = True
        search_state["query"] = ""
        list_header.place_forget()
        search_entry.delete(0, tk.END)
        search_entry.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.6)
        search_entry.focus_set()

    def _exit_search_mode():
        if not search_state["mode"]:
            return
        search_state["mode"] = False
        search_state["query"] = ""
        search_entry.delete(0, tk.END)
        search_entry.place_forget()
        list_header.place(relx=0.5, rely=0.5, anchor="center")
        populate_grid()
        root.focus_set()

    def _on_search_key_release(event=None):
        if not search_state["mode"]:
            return
        if event and event.keysym == "Escape":
            return
        query = search_entry.get()
        if query == search_state["query"]:
            return
        search_state["query"] = query
        populate_grid()

    def _on_enter(event=None):
        if not matching_workspaces:
            if not all_workspaces:
                open_workspace(None)
            return "break"
        target_ws = matching_workspaces[0]
        logger.info(f"Enter pressed: workspace='{target_ws['name']}'")
        open_workspace(target_ws)
        return "break"

    def _on_escape(event=None):
        if search_state["mode"]:
            _exit_search_mode()
            return "break"
        logger.info("Escape pressed, closing Pick Research...")
        root.destroy()
        return "break"

    def _on_key_press(event):
        if event.keysym == "Escape":
            return _on_escape(event)

        # Return / KP_Enter (handles Enter, Ctrl+Enter, Shift+Enter, Alt+Enter)
        if event.keysym in ("Return", "KP_Enter"):
            return _on_enter(event)

        # Ctrl+F: enter search mode
        if (event.state & 0x4) and event.keysym.lower() == "f":
            _enter_search_mode()
            return "break"

        # If already typing inside search_entry, let Entry widget handle character insertion
        if event.widget == search_entry:
            return

        # BackSpace when focus is outside search_entry
        if search_state["mode"] and event.keysym == "BackSpace":
            search_entry.focus_set()
            cur = search_entry.get()
            if cur:
                search_entry.delete(len(cur) - 1, tk.END)
            _on_search_key_release()
            return "break"

        # Ignore modifier keys or navigation keys
        if event.keysym in (
            "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R",
            "Super_L", "Super_R", "Caps_Lock", "Num_Lock", "Scroll_Lock",
            "Tab", "Up", "Down", "Left", "Right", "Home", "End", "Prior", "Next"
        ):
            return

        char_to_insert = utils.char_from_key_event(event)
        if char_to_insert:
            if not search_state["mode"]:
                _enter_search_mode()
            search_entry.focus_set()
            search_entry.insert(tk.END, char_to_insert)
            _on_search_key_release()
            return "break"

    list_header.bind("<Button-1>", lambda e: _enter_search_mode())
    search_entry.bind("<KeyRelease>", _on_search_key_release)
    search_entry.bind("<Escape>", _on_escape)
    search_entry.bind("<Control-f>", lambda e: "break")
    search_entry.bind("<Control-F>", lambda e: "break")

    for ret_key in (
        "<Return>", "<KP_Enter>",
        "<Control-Return>", "<Control-KP_Enter>",
        "<Shift-Return>", "<Shift-KP_Enter>",
        "<Alt-Return>", "<Alt-KP_Enter>",
    ):
        search_entry.bind(ret_key, _on_enter)
        root.bind_all(ret_key, _on_enter)

    root.bind_all("<KeyPress>", _on_key_press)
    root.bind_all("<Escape>", _on_escape)

    # Populate initial grid
    populate_grid()

    logger.info("Positioning window on second monitor...")
    utils.center_window_on_second_monitor(root)

    logger.info("Starting Tkinter mainloop (Pick Research window is now visible)...")
    root.mainloop()
    logger.info("Pick Research closed cleanly.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        import argparse

        parser = argparse.ArgumentParser(description="Pick Research Workspace Launcher")
        parser.add_argument(
            "workspace",
            nargs="?",
            default=None,
            help="Research workspace name or folder path to launch directly",
        )
        args = parser.parse_args()
        if args.workspace:
            workspaces = get_research_workspaces()
            matched = next(
                (ws for ws in workspaces if ws["name"].lower() == args.workspace.strip().lower()),
                None,
            )
            logger.info(f"Direct launch requested via CLI: workspace='{args.workspace}', matched={matched['name'] if matched else None}")
            open_workspace(matched if matched else args.workspace)
            sys.exit(0)
    create_dashboard()
