import os

ENTRY = (
    "Mix 200g flour, 15g sugar, 2 tsp baking powder, ½ tsp soda, ½ tsp salt, "
    "300ml buttermilk, 1 yolk, 40g brown butter; rest 10 min, "
    "fold in whipped white for lift, fry medium til bubbles pop, flip once"
)


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
