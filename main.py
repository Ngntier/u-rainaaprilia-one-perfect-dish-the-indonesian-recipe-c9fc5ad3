"""Ayam Bakar Taliwang: one perfect Indonesian dish.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

RECIPE = """AYAM BAKAR TALIWANG - Lombok's fiery grilled chicken, serves 4.

You need: 1 chicken (1.2 kg), quartered; 8 shallots, 5 garlic cloves, 6 red chillies, 3 bird's-eye, 2 candlenuts, 1 tsp shrimp paste (terasi), 1 thumb kencur, 1 tsp palm sugar, 1 tsp salt; 200 ml coconut milk, 2 limes, 2 tbsp oil.

Pound shallots, garlic, chillies, candlenuts, terasi and kencur to a smooth paste. Rub it over the chicken with 1 lime's juice, the sugar and salt; rest 30 minutes.

Heat the oil in a wok over medium heat and fry the chicken 3 minutes until the paste darkens and smells fragrant. Add coconut milk; simmer on low 15 minutes until the sauce thickens and clings.

Grill over medium-high charcoal (or a hot grill pan) 4 minutes a side, basting with sauce, until charred and the juices run clear. Serve with the sauce, steamed rice and lime wedges.

Smoke, kencur and chilli fill the air; the skin crackles, the flesh stays juicy, every bite smoky, spicy, sweet and sour."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
