import os

ENTRY = (
    "Mix 200g flour, 2 tsp baking powder, ½ tsp soda, ½ tsp salt, "
    "300ml buttermilk, 1 yolk, 40g brown butter; rest 10 minutes, "
    "fold in whipped white for lift, fry on medium till bubbles pop, flip once."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
