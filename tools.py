import random
from google.adk.tools import tool
from state import GameState

state = GameState()


@tool
def validate_move(move: str) -> dict:
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        state.invalid_attempts += 1
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state.user_bomb_used:
        return {"valid": False, "reason": "Bomb already used"}

    state.invalid_attempts = 0
    return {"valid": True}


@tool
def bot_choose_move() -> str:
    moves = ["rock", "paper", "scissors"]
    if not state.bot_bomb_used:
        moves.append("bomb")

    move = random.choice(moves)
    if move == "bomb":
        state.bot_bomb_used = True

    return move


@tool
def resolve_round(user_move: str, bot_move: str) -> str:
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if rules[user_move] == bot_move else "bot"


@tool
def update_game_state(user_move: str, bot_move: str, winner: str) -> dict:
    if user_move == "bomb":
        state.user_bomb_used = True

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    state.history.append({
        "round": state.round,
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner
    })

    state.round += 1

    return {
        "round": state.round - 1,
        "user_score": state.user_score,
        "bot_score": state.bot_score
    }
