# Agentic Coding Deck

A KMK-powered firmware project for turning a ScottoCMD-style open-source keyboard into an agentic coding control deck.

The deck is based on scotto_CMD by Joe Scotto, designed for Codex, Cursor, VS Code, terminal workflows, voice push-to-talk, and common Git/review tasks. It uses layers, macros, and a small OLED display so the keyboard behaves like a purpose-built coding agent command surface.

## Product Requirements Document

### Product Name

Agentic Coding Deck

### Overview

Agentic Coding Deck is a programmable KMK keyboard deck that gives developers physical controls for agent prompts, coding shortcuts, Git workflows, navigation, run/debug commands, and voice push-to-talk. The OLED display shows the active layer, what that layer does, the push-to-talk key, and the layer switch controls.

### Goal

Help developers work faster with agentic coding tools by making repeated coding-agent commands available as dedicated hardware actions.

### Target Users

- Developers using Codex, Cursor, VS Code, or other AI coding tools
- Engineers who want fast prompt macros
- Stream Deck users who prefer keyboard-native hardware
- Voice-first users who need a reliable push-to-talk key

### Core Use Cases

- Send common agent prompts with one key
- Switch between agent, code, Git, and navigation layers
- Use a dedicated push-to-talk button
- Trigger review, fix, test, commit, and PR drafting workflows
- See the active layer and switch hints on the OLED

### Current Hardware

- ScottoCMD-style open-source keyboard
- Raspberry Pi Pico / RP2040
- CircuitPython
- KMK firmware
- SSD1306 OLED display
- USB HID keyboard output

### Core Features

#### 1. Layered Keymap

- `AGENT`: prompt macros for agent workflows
- `CODE`: IDE/editing/navigation shortcuts
- `GIT`: Git and review workflows
- `NAV/RUN`: momentary layer for numbers, function keys, media, and terminal controls

#### 2. Agent Prompt Keys

- Plan task
- Explain code
- Fix bug
- Add tests
- Refactor
- Simplify
- Review diff
- Security check
- Add docs
- Draft commit message
- Draft PR summary
- Debug terminal error
- Use existing project patterns

#### 3. Push-to-Talk

- Former space key sends `F13`
- Present on every layer
- Can be bound as push-to-talk in voice/chat apps

#### 4. OLED Display

- Static current-layer screen
- Shows what the current layer does
- Shows `PTT=F13`
- Shows layer switch hints
- Does not cycle automatically

#### 5. Layer Switching

- Bottom-row second-from-right key cycles persistent layers:
  - `AGENT -> CODE -> GIT -> AGENT`
- Bottom-row far-right key is momentary:
  - hold for `NAV/RUN`
  - release to return

#### 6. Safety Controls

- Stop command: `Ctrl+C`
- Undo
- Save
- Review before commit/push
- Draft PR flow rather than blind direct publishing

### Non-Goals

- The keyboard does not directly call Codex APIs by itself
- The keyboard does not know live agent state without a companion app
- The first version does not dynamically sync with IDE state
- The base firmware does not require cloud services

### MVP Requirements

- KMK firmware boots cleanly
- All layers work
- PTT sends `F13`
- OLED shows the current layer
- Agent prompt macros type into the focused chat/input
- Layer switch keys are visible on OLED
- Original firmware backups are preserved during development

### Future Enhancements

- Companion desktop helper app
- Live Codex status on OLED
- Current Git branch and dirty file display
- Test/build status display
- Manual OLED page switch key
- Custom bitmap icons per layer
- Per-app profiles for Codex, Cursor, VS Code, and terminal
- Config file for editing prompts without modifying firmware

### Success Metrics

- User can trigger common agent prompts without typing them manually
- User can identify the active layer from the OLED at a glance
- PTT works reliably in voice apps
- Layer switching is understandable without memorization
- Firmware remains stable after unplug/replug

### Risks

- App shortcuts may differ across IDEs
- Prompt macros require the correct input field to be focused
- OLED text space is limited
- Live agent status requires a companion app beyond KMK
- Some apps may not detect `F13` for push-to-talk

## Keymap Summary

### Layer 0: AGENT

- Prompt macros: plan, status, explain, fix, tests, refactor, simplify, review, debug, patterns
- Utility keys: open command palette, open agent, copy, paste, save, terminal, stop, problems, Git panel
- PTT: `F13`
- Switch key: `CODE`
- Hold key: `NAV/RUN`

### Layer 1: CODE

- IDE controls: quick open, find, search all, comment, format, save
- Navigation: home, up, end, page up, left, down, right, page down
- Utility keys: undo, redo, copy, paste, terminal, problems, next/previous tab
- PTT: `F13`
- Switch key: `GIT`
- Hold key: `NAV/RUN`

### Layer 2: GIT

- Git/review prompts: review, commit message, PR draft, security, docs, tests, status, patterns, simplify, debug
- Git command macros: `git status`, `git diff`, `git log --oneline -5`, `git branch`, `git add -p`, `git commit`, `git push`, `gh pr create --draft`
- PTT: `F13`
- Switch key: `AGENT`
- Hold key: `NAV/RUN`

### Layer 3: NAV/RUN

- Numbers `1-0`
- Function keys `F1-F12`
- Media controls
- Volume controls
- PTT: `F13`
- Momentary layer only

## Installation

1. Connect the CircuitPython/KMK keyboard.
2. Back up the existing `code.py` from the keyboard drive.
3. Copy this repository's `code.py` to the root of the keyboard drive.
4. Wait for CircuitPython to reload, or unplug/replug the keyboard.
5. Bind push-to-talk in your voice app to `F13`.

## Notes

The firmware acts as a USB keyboard. Agent prompt keys type text into whatever chat or input field is focused. For deeper live status, a future companion desktop app can listen for local events and write status back to the board.
