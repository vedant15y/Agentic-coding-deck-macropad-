print("Starting Agentic Coding Deck")

import board
import busio
import adafruit_ssd1306

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.macros import Macros, Tap
from kmk.extensions.media_keys import MediaKeys


# ================= KEYBOARD =================
keyboard = KMKKeyboard()

layers = Layers()
macros = Macros(delay=8)
keyboard.modules.append(layers)
keyboard.modules.append(macros)

media = MediaKeys()
keyboard.extensions.append(media)


keyboard.col_pins = (
    board.GP1, board.GP2, board.GP3, board.GP4, board.GP5,
    board.GP6, board.GP7, board.GP8, board.GP9, board.GP10, board.GP11
)

keyboard.row_pins = (
    board.GP18, board.GP19, board.GP20, board.GP21, board.GP22
)

keyboard.diode_orientation = DiodeOrientation.COL2ROW


# ================= OLED =================
oled = None
last_oled_layer = None

try:
    i2c = busio.I2C(board.GP17, board.GP16)
    oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)
except Exception as err:
    print("OLED init failed:", err)


LAYER_SCREENS = (
    ("AGENT", "Plan Fix Tests", "Review Debug PR", "PTT=F13  SW>CODE", "HOLD=Nav/Run"),
    ("CODE", "Open Find Format", "Rename Run Debug", "PTT=F13  SW>GIT", "HOLD=Nav/Run"),
    ("GIT", "Status Diff Log", "Add Commit PR", "PTT=F13  SW>AGENT", "HOLD=Nav/Run"),
    ("NAV/RUN", "Nums 1-0 F1-F12", "Media Vol Esc Del", "Momentary layer", "Release=Back"),
)


# ================= OLED LAYER SWITCH =================
def update_layer_display():
    global last_oled_layer

    if oled is None:
        return

    try:
        layer = keyboard.active_layers[0]

        if layer == last_oled_layer:
            return

        last_oled_layer = layer
        lines = LAYER_SCREENS[layer] if layer < len(LAYER_SCREENS) else LAYER_SCREENS[0]

        oled.fill(0)
        oled.text(lines[0], 0, 0, 1)
        oled.text(lines[1], 0, 12, 1)
        oled.text(lines[2], 0, 24, 1)
        oled.text(lines[3], 0, 40, 1)
        oled.text(lines[4], 0, 52, 1)
        oled.show()
    except Exception as err:
        print("OLED update failed:", err)


keyboard.before_matrix_scan = update_layer_display


# ================= AGENTIC CODING MACROS =================
# These macros type prompts into the focused agent/chat input. Open the input
# first, then press a prompt key.
ASK_PLAN = KC.MACRO("Plan the smallest safe change for this task.")
ASK_STATUS = KC.MACRO("Summarize what you are doing and what changed so far.")
ASK_EXPLAIN = KC.MACRO("Explain the selected code and call out the important flow.")
ASK_FIX = KC.MACRO("Fix the selected bug with the smallest reasonable change.")
ASK_TESTS = KC.MACRO("Add focused tests for this behavior, then run them.")
ASK_REFACTOR = KC.MACRO("Refactor this to match existing patterns without changing behavior.")
ASK_SIMPLER = KC.MACRO("Make this simpler and easier to maintain.")
ASK_REVIEW = KC.MACRO("Review the current diff for bugs, risks, and missing tests.")
ASK_SECURITY = KC.MACRO("Check this code for security and data-handling issues.")
ASK_DOCS = KC.MACRO("Add concise documentation where it would help future readers.")
ASK_COMMIT = KC.MACRO("Write a clear conventional commit message for the current diff.")
ASK_PR = KC.MACRO("Draft a pull request summary with tests and risk notes.")
ASK_DEBUG = KC.MACRO("Use the latest terminal error to find the root cause and fix it.")
ASK_PATTERNS = KC.MACRO("Inspect nearby files and use the existing project patterns.")


# Common desktop/editor shortcuts. These are intentionally generic so they work
# well with VS Code, Cursor, terminals, and browser-based coding agents.
CMD_PALETTE = KC.LCTL(KC.LSFT(KC.P))
QUICK_OPEN = KC.LCTL(KC.P)
TERMINAL = KC.LCTL(KC.GRV)
SEARCH_ALL = KC.LCTL(KC.LSFT(KC.F))
FIND = KC.LCTL(KC.F)
SAVE = KC.LCTL(KC.S)
UNDO = KC.LCTL(KC.Z)
REDO = KC.LCTL(KC.Y)
COPY = KC.LCTL(KC.C)
PASTE = KC.LCTL(KC.V)
CUT = KC.LCTL(KC.X)
SELECT_ALL = KC.LCTL(KC.A)
NEXT_TAB = KC.LCTL(KC.TAB)
PREV_TAB = KC.LCTL(KC.LSFT(KC.TAB))
COMMENT = KC.LCTL(KC.SLSH)
FORMAT = KC.LSFT(KC.LALT(KC.F))
GIT_PANEL = KC.LCTL(KC.LSFT(KC.G))
PROBLEMS = KC.LCTL(KC.LSFT(KC.M))
STOP = KC.LCTL(KC.C)
PTT = KC.F13
OPEN_AGENT = KC.MACRO(Tap(CMD_PALETTE), 250, "Codex")


# ================= KEYMAP =================
keyboard.keymap = [

# ===== LAYER 0: AGENT =====
[
    KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO,
    KC.ESC, UNDO, KC.DEL, KC.BSPC,

    CMD_PALETTE, ASK_PLAN, ASK_STATUS, ASK_EXPLAIN, ASK_FIX, ASK_TESTS,
    ASK_REFACTOR, ASK_SIMPLER, ASK_REVIEW, ASK_DEBUG, ASK_PATTERNS,

    KC.LSFT, OPEN_AGENT, COPY, PASTE, ASK_SECURITY,
    ASK_DOCS, ASK_COMMIT, ASK_PR, SAVE, KC.ENT, KC.ENT,

    KC.NO,
    UNDO, REDO, CUT, PASTE, SELECT_ALL,
    TERMINAL, STOP, PROBLEMS, GIT_PANEL, KC.RSFT,

    KC.NO,
    KC.LCTL,
    KC.NO, KC.NO, KC.NO,
    PTT,
    KC.NO, KC.NO, KC.NO,
    KC.TO(1),
    KC.MO(3)
],


# ===== LAYER 1: CODE =====
[
    KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO,
    KC.ESC, UNDO, KC.DEL, KC.BSPC,

    QUICK_OPEN, FIND, SEARCH_ALL, COMMENT, FORMAT, SAVE,
    KC.F2, KC.F5, KC.F9, KC.F10, KC.F11,

    KC.LSFT, KC.HOME, KC.UP, KC.END, KC.PGUP,
    KC.LEFT, KC.DOWN, KC.RIGHT, KC.PGDN, KC.ENT, KC.ENT,

    KC.NO,
    UNDO, REDO, COPY, PASTE, SELECT_ALL,
    TERMINAL, PROBLEMS, NEXT_TAB, PREV_TAB, KC.RSFT,

    KC.NO,
    KC.LCTL,
    KC.NO, KC.NO, KC.NO,
    PTT,
    KC.NO, KC.NO, KC.NO,
    KC.TO(2),
    KC.MO(3)
],


# ===== LAYER 2: GIT / REVIEW =====
[
    KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO,
    KC.ESC, UNDO, KC.DEL, KC.BSPC,

    GIT_PANEL, ASK_REVIEW, ASK_COMMIT, ASK_PR, ASK_SECURITY, ASK_DOCS,
    ASK_TESTS, ASK_STATUS, ASK_PATTERNS, ASK_SIMPLER, ASK_DEBUG,

    KC.LSFT, KC.MACRO("git status"), KC.MACRO("git diff"), KC.MACRO("git log --oneline -5"), KC.MACRO("git branch"),
    KC.MACRO("git add -p"), KC.MACRO("git commit"), KC.MACRO("git push"), KC.MACRO("gh pr create --draft"), KC.ENT, KC.ENT,

    KC.NO,
    UNDO, REDO, COPY, PASTE, SELECT_ALL,
    TERMINAL, STOP, PROBLEMS, GIT_PANEL, KC.RSFT,

    KC.NO,
    KC.LCTL,
    KC.NO, KC.NO, KC.NO,
    PTT,
    KC.NO, KC.NO, KC.NO,
    KC.TO(0),
    KC.MO(3)
],


# ===== LAYER 3: NAV / RUN, momentary from bottom-right =====
[
    KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO, KC.NO,
    KC.ESC, UNDO, KC.DEL, KC.BSPC,

    KC.TAB, KC.N1, KC.N2, KC.N3, KC.N4, KC.N5,
    KC.N6, KC.N7, KC.N8, KC.N9, KC.N0,

    KC.LSFT, KC.F1, KC.F2, KC.F3, KC.F4,
    KC.F5, KC.F6, KC.F7, KC.F8, KC.F9, KC.ENT,

    KC.NO,
    KC.F10, KC.F11, KC.F12, KC.MPLY, KC.MNXT,
    KC.MPRV, KC.VOLU, KC.VOLD, KC.MUTE, KC.RSFT,

    KC.NO,
    KC.LCTL,
    KC.NO, KC.NO, KC.NO,
    PTT,
    KC.NO, KC.NO, KC.NO,
    KC.TRNS,
    KC.TRNS
]

]


if __name__ == '__main__':
    keyboard.go()
