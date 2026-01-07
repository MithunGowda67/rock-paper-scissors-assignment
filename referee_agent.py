from google.adk.agents import Agent
from tools import (
    validate_move,
    bot_choose_move,
    resolve_round,
    update_game_state,
    state
)
from input_handler import get_text_input, get_voice_input
from voice import speak


agent = Agent(
    name="RPSPlusRefereeAgent",
    instructions="""
You are an AI referee for Rock–Paper–Scissors–Plus.
Explain rules briefly, validate moves via tools,
announce round results, and end the game after 3 rounds.
""",
    tools=[
        validate_move,
        bot_choose_move,
        resolve_round,
        update_game_state
    ]
)


def explain_rules():
    rules = (
        "Rules:\n"
        "• Best of 3 rounds\n"
        "• Moves: rock, paper, scissors, bomb (once)\n"
        "• Bomb beats all moves\n"
        "• Bomb vs bomb = draw\n"
        "• Invalid input wastes the round\n"
    )
    print(rules)
    speak(rules)


def choose_input_mode():
    mode = input("Choose input mode (text / voice): ").strip().lower()
    return "voice" if mode == "voice" else "text"


def run_game():
    explain_rules()
    input_mode = choose_input_mode()

    while state.round <= state.max_rounds:
        if input_mode == "voice":
            user_move = get_voice_input()
            if not user_move:
                print("Could not understand. Round wasted.")
                speak("I could not understand. The round is wasted.")
                state.round += 1
                continue
        else:
            user_move = get_text_input(
                f"Round {state.round} - Enter your move: "
            )

        validation = validate_move(user_move)
        if not validation["valid"]:
            msg = f"Invalid move: {validation['reason']}. Round wasted."
            print(msg)
            speak(msg)
            state.round += 1
            continue

        bot_move = bot_choose_move()
        winner = resolve_round(user_move, bot_move)
        update_game_state(user_move, bot_move, winner)

        result = (
            f"Round {state.round - 1}\n"
            f"You played {user_move}\n"
            f"Bot played {bot_move}\n"
            f"Winner: {winner.upper()}\n"
        )
        print(result)
        speak(result)

    final = (
        f"Game Over!\n"
        f"Final Score — You: {state.user_score}, Bot: {state.bot_score}\n"
    )
    print(final)
    speak(final)


if __name__ == "__main__":
    run_game()
