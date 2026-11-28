from hero import CLASSES, create_hero, show_stats


def main():
    print("=== PYTHONPROLAB STUDIO: DUNGEON CODE ===")
    name = input("Введіть ім'я героя: ").strip() or "Безіменний"
    print("Доступні класи:", ", ".join(CLASSES))
    hero_class = input("Оберіть клас: ").strip().capitalize()

    if hero_class not in CLASSES:
        print("Такого класу немає, автоматично обрано клас Воїн.")

    player = create_hero(name, hero_class)
    show_stats(player)


if __name__ == "__main__":
    main()