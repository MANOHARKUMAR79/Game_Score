# Player Score Calculator

# Input collection
player_name = input("Enter player name: ")

games_played = int(input("Enter number of games played: "))
total_score = int(input("Enter total score: "))

# Computation
if games_played == 0:
    average_score = 0
else:
    average_score = total_score / games_played

# Output display
print("\n--- Player Score Summary ---")
print(f"Player: {player_name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score}")