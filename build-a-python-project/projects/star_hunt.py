TRACK_SIZE = 9
MOVE_BUDGET = 9
STAR_POSITIONS = (1, 4, 7)


def play():
    position = 0
    stars = set(STAR_POSITIONS)
    moves = 0
    print("You are @. Pick up every * before your moves run out.")
    while stars and moves < MOVE_BUDGET:
        track = "".join(
            "@" if spot == position else "*" if spot in stars else "."
            for spot in range(TRACK_SIZE)
        )
        print(f"{track}    {MOVE_BUDGET - moves} moves left    {len(stars)} stars left")
        direction = input("A left, D right, Q quit: ").strip().lower()
        if direction == "q":
            return
        if direction not in ("a", "d"):
            print("Choose A, D, or Q.")
            continue
        step = -1 if direction == "a" else 1
        position = max(0, min(TRACK_SIZE - 1, position + step))
        stars.discard(position)
        moves += 1

    print(f"Collected {len(STAR_POSITIONS) - len(stars)} of {len(STAR_POSITIONS)} stars.")


if __name__ == "__main__":
    play()
