import random

player_wins = 0
opponent_wins = 0
match = 1

print("HAND CRICKET: 5-MATCH SERIES")

# Loop through up to 5 matches
while match <= 5:
    # Stop early if someone already won 3 matches
    if player_wins == 3 or opponent_wins == 3:
        break

    print("")
    print("MATCH", match, "of 5")

    # 1. TOSS
    call = input("Toss time! Type odd or even: ")
    while call != "odd" and call != "even":
        call = input("Wrong input! Type odd or even: ")

    p_toss = int(input("Throw a number for toss (1-6): "))
    while p_toss < 1 or p_toss > 6:
        p_toss = int(input("Pick a number from 1 to 6: "))

    o_toss = random.randint(1, 6)
    total = p_toss + o_toss
    print("Opponent threw", o_toss, "Total is", total)

    # Check if total is even or odd
    if total % 2 == 0:
        result = "even"
    else:
        result = "odd"

    # Decide who won the toss
    if call == result:
        decision = input("You won the toss! Type bat or bowl: ")
        while decision != "bat" and decision != "bowl":
            decision = input("Wrong input! Type bat or bowl: ")
        
        if decision == "bat":
            player_bats_first = True
        else:
            player_bats_first = False
    else:
        decision = random.choice(["bat", "bowl"])
        print("Opponent won the toss and chose to", decision, "first!")
        
        if decision == "bowl":
            player_bats_first = True
        else:
            player_bats_first = False

    # 2. PLAY THE MATCH
    if player_bats_first == True:
        # INNINGS 1: YOU BAT
        print("")
        print("Your Batting")
        player_score = 0
        while True:
            print("[You", player_wins, "/5 | Opponent", opponent_wins, "/5]")
            p_num = int(input("Enter run (1-6): "))
            while p_num < 1 or p_num > 6:
                p_num = int(input("Pick a number from 1 to 6: "))
                
            o_num = random.randint(1, 6)
            print("Opponent bowled:", o_num)

            if p_num == o_num:
                print("OUT! Your score:", player_score)
                break
            else:
                player_score = player_score + p_num
                print("Your Score:", player_score)
                print("")

        # INNINGS 2: OPPONENT BATS
        target = player_score + 1
        print("")
        print("Opponent Batting (Target:", target, ")")
        opponent_score = 0
        while opponent_score < target:
            print("[You", player_wins, "/5 | Opponent", opponent_wins, "/5]")
            p_num = int(input("Enter bowl (1-6): "))
            while p_num < 1 or p_num > 6:
                p_num = int(input("Pick a number from 1 to 6: "))
                
            o_num = random.randint(1, 6)
            print("Opponent played:", o_num)

            if p_num == o_num:
                print("OUT! Opponent score:", opponent_score)
                break
            else:
                opponent_score = opponent_score + o_num
                print("Opponent Score:", opponent_score, "| Target:", target)
                print("")

    else:
        # INNINGS 1: OPPONENT BATS
        print("")
        print("Opponent Batting")
        opponent_score = 0
        while True:
            print("[You", player_wins, "/5 | Opponent", opponent_wins, "/5]")
            p_num = int(input("Enter bowl (1-6): "))
            while p_num < 1 or p_num > 6:
                p_num = int(input("Pick a number from 1 to 6: "))
                
            o_num = random.randint(1, 6)
            print("Opponent played:", o_num)

            if p_num == o_num:
                print("OUT! Opponent score:", opponent_score)
                break
            else:
                opponent_score = opponent_score + o_num
                print("Opponent Score:", opponent_score)
                print("")

        # INNINGS 2: YOU BAT
        target = opponent_score + 1
        print("")
        print("Your Batting (Target:", target, ")")
        player_score = 0
        while player_score < target:
            print("[You", player_wins, "/5 | Opponent", opponent_wins, "/5]")
            p_num = int(input("Enter run (1-6): "))
            while p_num < 1 or p_num > 6:
                p_num = int(input("Pick a number from 1 to 6: "))
                
            o_num = random.randint(1, 6)
            print("Opponent bowled:", o_num)

            if p_num == o_num:
                print("OUT! Your score:", player_score)
                break
            else:
                player_score = player_score + p_num
                print("Your Score:", player_score, "| Target:", target)
                print("")

    # 3. CHECK MATCH WINNER
    print("")
    if player_score > opponent_score:
        print("You won Match", match, "!")
        player_wins = player_wins + 1
    elif opponent_score > player_score:
        print("Opponent won Match", match, "!")
        opponent_wins = opponent_wins + 1
    else:
        print("Match", match, "is a Tie!")

    match = match + 1

# 4. FINAL SERIES RESULT
print("")
print("FINAL SCORE: You", player_wins, "/5 | Opponent", opponent_wins, "/5")
if player_wins > opponent_wins:
    print("YOU WON THE SERIES!")
elif opponent_wins > player_wins:
    print("OPPONENT WON THE SERIES!")
else:
    print("THE SERIES IS A DRAW!")
