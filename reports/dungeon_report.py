from operator import itemgetter


def display_players(records):

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")

    for index, player in enumerate(records, 1):

        hp = player["hp"]

        if hp <= 0:
            status = "Đã gục ngã"

        elif hp < 50:
            status = "Nguy hiểm"

        elif hp < 100:
            status = "Ổn định"

        else:
            status = "Sung sức"

        print(
            f"{index}. "
            f"Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {status}"
        )


def show_leaderboard(records):

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    ranking = sorted(
        records,
        key=lambda player: (
            player["level"],
            player["gold"],
            player["hp"]
        ),
        reverse=True
    )

    print(
        "\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---"
    )

    for index, player in enumerate(ranking, 1):

        print(
            f"{index}. "
            f"{player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )