# Rock–Paper–Scissors–Plus AI Referee (Google ADK Style)

## Overview
This project implements a minimal conversational AI referee for a **Rock–Paper–Scissors–Plus** game.
The agent enforces game rules, tracks state across turns, and provides clear round-by-round feedback.

The solution follows a **Google ADK–style architecture**, emphasizing separation of concerns between
agent orchestration, game logic (tools), and state management.

The game runs in a simple conversational loop via the command line.

---

## Design Intent
The primary goal of this project is to demonstrate **agent design and reasoning**, not UI polish.
The LLM (agent) is treated strictly as an **orchestrator**, while all deterministic logic and
state mutation are handled through explicit tools.

This mirrors real-world agent systems where reliability, debuggability, and predictability are critical.

---

## Game Rules
- Best of 3 rounds
- Valid moves: `rock`, `paper`, `scissors`, `bomb`
- `bomb` can be used **once per player per game**
- `bomb` beats all other moves
- `bomb` vs `bomb` results in a draw
- Invalid input **wastes the round**
- Game ends automatically after 3 rounds

---

## State Model
Game state is stored outside the prompt in a dedicated `GameState` object, which tracks:
- Current round and maximum rounds
- User and bot scores
- Bomb usage flags for both players
- Invalid input attempts
- Round history (moves and outcomes)

This avoids reliance on prompt memory and ensures state persistence across turns.

---

## Agent & Tool Design
A single referee agent coordinates the interaction.

### Explicit Tools
The following tools encapsulate all game logic and state mutation:
- `validate_move` – validates user input and bomb constraints
- `bot_choose_move` – selects the bot’s move while respecting bomb limits
- `resolve_round` – determines the round winner
- `update_game_state` – mutates persistent game state

All critical decisions occur inside tools, not inside free-form agent responses.

---

## Architecture Separation
- **Intent Understanding**: Interpreting user input (text or voice) as a move
- **Game Logic**: Enforced through explicit tools
- **Response Generation**: Clear textual output with optional voice narration

This clean separation keeps the agent predictable and testable.

---

## Optional Voice Interaction
Rock–Paper–Scissors is naturally a spoken, turn-based game.
The system therefore supports **optional voice input and voice output**.

### Voice Input
- Implemented using **PocketSphinx** in **keyword-spotting mode**
- Constrained vocabulary (`rock`, `paper`, `scissors`, `bomb`) to improve reliability
- Fully offline (no external APIs)
- Optional and non-blocking — text input remains the default and fallback

### Voice Output
- Implemented using offline text-to-speech (`pyttsx3`)
- Used only as a presentation layer
- Does not affect agent logic or state

Voice interaction is designed as an interchangeable modality, not a dependency.

---

## ADK Implementation Note
Google ADK primitives (`Agent`, `tool`) are represented using lightweight local interfaces
to keep the submission self-contained and dependency-free, while preserving the intended
agent/tool/state architecture.

---

## Tradeoffs
- CLI-based interaction instead of a UI
- Random bot strategy (no adaptive learning)
- No persistence across sessions
- Voice input accuracy depends on environment and microphone quality

These choices were made deliberately to keep the focus on agent correctness and design clarity.

---

## Future Improvements
- Smarter bot strategies
- Structured JSON outputs for frontend integration
- Multi-game sessions
- Multi-agent extensions
- Optional UI layer

---

## How to Run
From the project root directory:

```bash
python referee_agent.py
