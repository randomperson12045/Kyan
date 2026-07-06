# ============================================================
# RECYCLEWISE JUNIOR
# A Kid-Friendly Recycling Tutor
# Created by: Kyan Ong
#
# Purpose:
# This program helps younger children learn how to recycle
# correctly. It uses a rule-based AI decision system with
# a larger item database, simple questions and explanations.
# ============================================================

print(("============================================================"))
print("RECYCLEWISE JUNIOR")
print("A Kid-Friendly Recycling Tutor")
print(("============================================================"))

print("\nRecycleWise Junior helps children decide what to do with everyday items.")
print("It explains whether an item should go into:")
print("- Blue recycling bin")
print("- General waste")
print("- E-waste bin")
print("- Donation / reuse")
print("- Ask an adult")

print("\nThis program uses rule-based AI.")
print("That means it uses a knowledge database and simple decision rules.")

# ============================================================
# Knowledge Database
# ============================================================

items = {
    # ---------------- BLUE BIN: PAPER ----------------
    "newspaper": {
        "category": "blue bin",
        "reason": "Newspaper is paper and can usually be recycled if it is clean and dry.",
        "tip": "Keep paper dry. Wet paper may not be suitable for recycling."
    },
    "worksheet": {
        "category": "blue bin",
        "reason": "Worksheets are paper and can usually be recycled if they are clean and dry.",
        "tip": "Remove plastic covers or food stains before recycling."
    },
    "magazine": {
        "category": "blue bin",
        "reason": "Magazines are paper-based and can usually go into the blue recycling bin.",
        "tip": "Do not recycle magazines if they are wet or oily."
    },
    "cardboard": {
        "category": "blue bin",
        "reason": "Cardboard can usually be recycled if it is clean and dry.",
        "tip": "Flatten cardboard boxes before recycling."
    },
    "cardboard box": {
        "category": "blue bin",
        "reason": "Cardboard boxes can usually be recycled if they are clean and dry.",
        "tip": "Flatten the box to save space in the recycling bin."
    },
    "envelope": {
        "category": "blue bin",
        "reason": "Paper envelopes can usually be recycled.",
        "tip": "Remove plastic windows if possible."
    },
    "paper bag": {
        "category": "blue bin",
        "reason": "Paper bags can usually be recycled if they are clean.",
        "tip": "If the paper bag has food stains, do not recycle it."
    },

    # ---------------- BLUE BIN: PLASTIC ----------------
    "plastic bottle": {
        "category": "blue bin",
        "reason": "Plastic bottles can usually be recycled if they are empty, clean and dry.",
        "tip": "Empty the bottle and rinse it before recycling."
    },
    "water bottle": {
        "category": "blue bin",
        "reason": "Plastic water bottles can usually be recycled if they are empty.",
        "tip": "Empty leftover water before recycling."
    },
    "detergent bottle": {
        "category": "blue bin",
        "reason": "Detergent bottles are usually recyclable plastic if rinsed properly.",
        "tip": "Rinse and dry it before placing it in the blue bin."
    },
    "shampoo bottle": {
        "category": "blue bin",
        "reason": "Shampoo bottles can usually be recycled if they are empty and clean.",
        "tip": "Rinse away leftover shampoo."
    },
    "milk bottle": {
        "category": "clean first",
        "reason": "Milk bottles may be recyclable, but milk residue can cause contamination.",
        "tip": "Rinse and dry before recycling."
    },
    "yoghurt cup": {
        "category": "clean first",
        "reason": "Yoghurt cups often contain food residue.",
        "tip": "Rinse and dry before recycling. If too dirty, throw it away."
    },
    "bubble tea cup": {
        "category": "clean first",
        "reason": "Bubble tea cups often contain drink, sugar or toppings.",
        "tip": "Empty, rinse and dry the cup before recycling."
    },
    "takeaway container": {
        "category": "clean first",
        "reason": "Takeaway containers are often oily or stained with food.",
        "tip": "If it cannot be cleaned, throw it into general waste."
    },

    # ---------------- BLUE BIN: METAL ----------------
    "drink can": {
        "category": "blue bin",
        "reason": "Drink cans are metal and can usually be recycled.",
        "tip": "Empty the can before recycling."
    },
    "soft drink can": {
        "category": "blue bin",
        "reason": "Soft drink cans are usually recyclable metal.",
        "tip": "Empty leftover drink first."
    },
    "food can": {
        "category": "clean first",
        "reason": "Food cans are metal, but leftover food can contaminate recyclables.",
        "tip": "Rinse the can before recycling."
    },
    "aluminium tray": {
        "category": "clean first",
        "reason": "Aluminium trays can be recycled if they are not oily or covered with food.",
        "tip": "Clean it first. If oily, place it in general waste."
    },

    # ---------------- BLUE BIN: GLASS ----------------
    "glass bottle": {
        "category": "blue bin",
        "reason": "Glass bottles can usually be recycled if they are empty and clean.",
        "tip": "Handle carefully and do not recycle broken glass without adult help."
    },
    "glass jar": {
        "category": "blue bin",
        "reason": "Glass jars can usually be recycled if clean and dry.",
        "tip": "Rinse away leftover sauce or jam."
    },
    "jam jar": {
        "category": "clean first",
        "reason": "Jam jars are glass, but sticky food residue should be cleaned first.",
        "tip": "Rinse and dry before recycling."
    },

    # ---------------- GENERAL WASTE ----------------
    "tissue": {
        "category": "general waste",
        "reason": "Used tissue is usually dirty and should not go into the recycling bin.",
        "tip": "Put used tissue into general waste."
    },
    "wet tissue": {
        "category": "general waste",
        "reason": "Wet tissue is not suitable for the blue recycling bin.",
        "tip": "Throw it into general waste."
    },
    "straw": {
        "category": "general waste",
        "reason": "Plastic straws are small and difficult to recycle properly.",
        "tip": "Reduce use of disposable straws where possible."
    },
    "plastic straw": {
        "category": "general waste",
        "reason": "Plastic straws are usually not placed in the blue recycling bin.",
        "tip": "Use reusable straws if possible."
    },
    "styrofoam": {
        "category": "general waste",
        "reason": "Styrofoam is not accepted in many recycling systems.",
        "tip": "Throw it into general waste."
    },
    "food waste": {
        "category": "general waste",
        "reason": "Food waste contaminates recyclables.",
        "tip": "Food waste should never go into the blue recycling bin."
    },
    "mask": {
        "category": "general waste",
        "reason": "Used masks are hygiene waste and should not be recycled.",
        "tip": "Throw used masks into general waste."
    },
    "diaper": {
        "category": "general waste",
        "reason": "Diapers are hygiene waste and cannot be recycled in the blue bin.",
        "tip": "Throw diapers into general waste."
    },
    "paper cup": {
        "category": "general waste",
        "reason": "Many paper cups have plastic lining and may contain drink residue.",
        "tip": "Unless clearly accepted, throw it into general waste."
    },
    "pizza box": {
        "category": "general waste",
        "reason": "Pizza boxes are often oily and food-stained.",
        "tip": "If the box is clean, recycle the clean parts only. Oily parts go to general waste."
    },

    # ---------------- E-WASTE ----------------
    "laptop": {
        "category": "e-waste",
        "reason": "A laptop is electronic waste and should not go into the blue bin.",
        "tip": "Ask an adult to bring it to an e-waste collection point."
    },
    "calculator": {
        "category": "e-waste",
        "reason": "Calculators are electronic waste and should not be recycled in the blue bin.",
        "tip": "Ask an adult to bring it to an e-waste collection point."
    },
    "phone": {
        "category": "e-waste",
        "reason": "Phones contain electronic parts and batteries.",
        "tip": "Use an e-waste collection point."
    },
    "mobile phone": {
        "category": "e-waste",
        "reason": "Mobile phones are e-waste.",
        "tip": "Do not place phones in the blue recycling bin."
    },
    "charger": {
        "category": "e-waste",
        "reason": "Chargers are electronic accessories.",
        "tip": "Bring chargers to e-waste collection."
    },
    "wire": {
        "category": "e-waste",
        "reason": "Wires and cables are electronic accessories and should not go into the blue bin.",
        "tip": "Ask an adult to dispose of them at an e-waste point."
    },
    "wires": {
        "category": "e-waste",
        "reason": "Wires are electronic accessories and should not go into the blue bin.",
        "tip": "Ask an adult to bring them to an e-waste collection point."
    },
    "cable": {
        "category": "e-waste",
        "reason": "Cables are e-waste accessories.",
        "tip": "Do not throw cables into the blue bin."
    },
    "battery": {
        "category": "dangerous e-waste",
        "reason": "Batteries can be dangerous if thrown into the wrong bin.",
        "tip": "Ask an adult to bring batteries to a proper battery or e-waste collection point."
    },
    "power bank": {
        "category": "dangerous e-waste",
        "reason": "Power banks contain batteries and can be a fire risk if thrown away wrongly.",
        "tip": "Ask an adult to bring it to an e-waste collection point."
    },
    "keyboard": {
        "category": "e-waste",
        "reason": "Keyboards are electronic accessories.",
        "tip": "Use e-waste collection."
    },
    "mouse": {
        "category": "e-waste",
        "reason": "A computer mouse is an electronic accessory.",
        "tip": "Use e-waste collection."
    },
    "earphones": {
        "category": "e-waste",
        "reason": "Earphones contain electronic parts.",
        "tip": "Use e-waste collection if available."
    },

    # ---------------- DONATE / REUSE ----------------
    "clothes": {
        "category": "donate",
        "reason": "Clothes should not go into the blue bin.",
        "tip": "If they are clean and usable, donate or reuse them."
    },
    "shoes": {
        "category": "donate",
        "reason": "Shoes are not for the blue recycling bin.",
        "tip": "Donate if they are still usable."
    },
    "school bag": {
        "category": "donate",
        "reason": "A school bag can often be reused.",
        "tip": "Donate it if it is still in good condition."
    },
    "toy": {
        "category": "donate",
        "reason": "Toys should not go into the blue bin.",
        "tip": "If the toy still works, donate or give it to someone else."
    },
    "book": {
        "category": "donate",
        "reason": "Books can often be reused or donated.",
        "tip": "Donate readable books. Recycle only if they are not usable and are clean paper."
    },

    # ---------------- ASK ADULT / SPECIAL ----------------
    "medicine": {
        "category": "ask adult",
        "reason": "Medicine should not be thrown away carelessly.",
        "tip": "Ask an adult or pharmacist how to dispose of it safely."
    },
    "paint can": {
        "category": "ask adult",
        "reason": "Paint cans may contain chemicals.",
        "tip": "Ask an adult for safe disposal."
    },
    "aerosol can": {
        "category": "ask adult",
        "reason": "Aerosol cans can be dangerous if not empty.",
        "tip": "Ask an adult before disposal."
    },
    "broken glass": {
        "category": "ask adult",
        "reason": "Broken glass can injure cleaners and recycling workers.",
        "tip": "Ask an adult to wrap and dispose of it safely."
    },
    "mirror": {
        "category": "general waste",
        "reason": "Mirrors are usually not accepted as normal glass recycling.",
        "tip": "Dispose carefully as general waste."
    },
    "ceramic plate": {
        "category": "general waste",
        "reason": "Ceramic is not the same as recyclable glass.",
        "tip": "Dispose carefully as general waste."
    }
}

# ============================================================
# Statistics
# ============================================================

items_checked = 0
blue_bin_count = 0
clean_first_count = 0
general_waste_count = 0
ewaste_count = 0
donate_count = 0
ask_adult_count = 0
unknown_count = 0
eco_score = 0

# ============================================================
# Helper Functions
# ============================================================

def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").lower().strip()

        if answer == "yes" or answer == "y":
            return True
        elif answer == "no" or answer == "n":
            return False
        else:
            print("Please answer yes or no.")


def print_box(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def show_decision(decision, reason, tip, points):
    global eco_score

    eco_score += points

    print("\n------------------------------------------------------------")
    print("RECYCLEWISE JUNIOR SAYS:")
    print("------------------------------------------------------------")
    print("Decision:", decision)
    print("\nWhy?")
    print(reason)
    print("\nWhat should you do?")
    print(tip)
    print("\nEco Points Earned:", points)
    print("Total Eco Score:", eco_score)
    print("------------------------------------------------------------")


def give_fun_fact(category):
    print("\nDid you know?")

    if category == "blue bin":
        print("Recycling works best when items are clean and dry.")
    elif category == "clean first":
        print("Food and drink left inside containers can dirty other recyclables.")
    elif category == "general waste":
        print("Not everything that looks like plastic or paper can go into the blue bin.")
    elif category == "e-waste":
        print("E-waste contains electronic parts that need special recycling.")
    elif category == "dangerous e-waste":
        print("Batteries can be dangerous if they are thrown into the wrong bin.")
    elif category == "donate":
        print("Reusing an item is often better than throwing it away.")
    elif category == "ask adult":
        print("Some items can be dangerous, so children should ask an adult first.")
    else:
        print("When unsure, it is better to ask than to guess.")


def classify_known_item(item, data):
    global blue_bin_count
    global clean_first_count
    global general_waste_count
    global ewaste_count
    global donate_count
    global ask_adult_count

    category = data["category"]
    reason = data["reason"]
    tip = data["tip"]

    if category == "blue bin":
        dirty = ask_yes_no("Is there food, drink, oil or sauce on it?")

        if dirty:
            clean_first_count += 1
            show_decision(
                "CLEAN IT FIRST",
                "This item can usually be recycled, but dirty items can spoil other recyclables.",
                "Rinse or wipe it clean, dry it, then place it in the blue recycling bin.",
                8
            )
            give_fun_fact("clean first")
        else:
            blue_bin_count += 1
            show_decision(
                "BLUE RECYCLING BIN",
                reason,
                tip,
                10
            )
            give_fun_fact("blue bin")

    elif category == "clean first":
        dirty = ask_yes_no("Is there food, drink, oil or sauce on it?")

        if dirty:
            clean_first_count += 1
            show_decision(
                "CLEAN IT FIRST",
                reason,
                tip,
                8
            )
            give_fun_fact("clean first")
        else:
            blue_bin_count += 1
            show_decision(
                "BLUE RECYCLING BIN",
                "This item is clean and can usually be recycled.",
                "Place it in the blue recycling bin.",
                10
            )
            give_fun_fact("blue bin")

    elif category == "general waste":
        general_waste_count += 1
        show_decision(
            "GENERAL WASTE",
            reason,
            tip,
            7
        )
        give_fun_fact("general waste")

    elif category == "e-waste":
        ewaste_count += 1
        show_decision(
            "E-WASTE COLLECTION POINT",
            reason,
            tip,
            10
        )
        give_fun_fact("e-waste")

    elif category == "dangerous e-waste":
        ewaste_count += 1
        ask_adult_count += 1
        show_decision(
            "ASK AN ADULT - E-WASTE",
            reason,
            tip,
            10
        )
        give_fun_fact("dangerous e-waste")

    elif category == "donate":
        can_reuse = ask_yes_no("Can someone still use it?")

        if can_reuse:
            donate_count += 1
            show_decision(
                "DONATE OR REUSE",
                reason,
                tip,
                10
            )
            give_fun_fact("donate")
        else:
            general_waste_count += 1
            show_decision(
                "GENERAL WASTE",
                "If it cannot be used anymore, it may need to be thrown away.",
                "Throw it away carefully, or ask an adult if unsure.",
                6
            )
            give_fun_fact("general waste")

    elif category == "ask adult":
        ask_adult_count += 1
        show_decision(
            "ASK AN ADULT",
            reason,
            tip,
            9
        )
        give_fun_fact("ask adult")


def classify_unknown_item(item):
    global unknown_count
    global blue_bin_count
    global clean_first_count
    global general_waste_count
    global ewaste_count
    global donate_count
    global ask_adult_count

    unknown_count += 1

    print("\nI do not recognise this item yet.")
    print("I will ask a few simple questions.")

    electric = ask_yes_no("Does it need batteries, charging or electricity?")
    if electric:
        ewaste_count += 1
        show_decision(
            "PROBABLY E-WASTE",
            "Items that need electricity or batteries should not go into the blue bin.",
            "Ask an adult to bring it to an e-waste collection point.",
            8
        )
        give_fun_fact("e-waste")
        return

    dangerous = ask_yes_no("Can it cut, burn, leak chemicals or hurt someone?")
    if dangerous:
        ask_adult_count += 1
        show_decision(
            "ASK AN ADULT",
            "This item may be unsafe for a child to throw away alone.",
            "Ask an adult how to dispose of it safely.",
            8
        )
        give_fun_fact("ask adult")
        return

    reusable = ask_yes_no("Can someone still use it?")
    if reusable:
        donate_count += 1
        show_decision(
            "DONATE OR REUSE",
            "If an item can still be used, reusing it may be better than throwing it away.",
            "Donate it, give it to someone else, or reuse it.",
            8
        )
        give_fun_fact("donate")
        return

    dirty = ask_yes_no("Is there food, drink, oil or sauce on it?")
    if dirty:
        general_waste_count += 1
        show_decision(
            "GENERAL WASTE OR CLEAN FIRST",
            "Dirty items can contaminate recyclables.",
            "If it can be cleaned, clean and dry it first. If not, throw it into general waste.",
            6
        )
        give_fun_fact("clean first")
        return

    common_material = ask_yes_no("Is it clearly paper, plastic, metal or glass?")
    if common_material:
        blue_bin_count += 1
        show_decision(
            "POSSIBLY BLUE BIN",
            "Items made mainly of clean paper, plastic, metal or glass may be recyclable.",
            "If it is clean and dry, place it in the blue bin. If unsure, ask an adult.",
            7
        )
        give_fun_fact("blue bin")
    else:
        general_waste_count += 1
        show_decision(
            "GENERAL WASTE",
            "The item does not clearly match common recycling groups.",
            "Throw it into general waste, or ask an adult if unsure.",
            5
        )
        give_fun_fact("general waste")


def show_final_report():
    print_box("FINAL LEARNING REPORT")

    print("Items checked:", items_checked)
    print("Blue bin items:", blue_bin_count)
    print("Clean-first items:", clean_first_count)
    print("General waste items:", general_waste_count)
    print("E-waste items:", ewaste_count)
    print("Donate / reuse items:", donate_count)
    print("Ask adult items:", ask_adult_count)
    print("Unknown items handled:", unknown_count)
    print("Final Eco Score:", eco_score)

    print("\nWhat did you learn?")

    if clean_first_count >= 2:
        print("- Many recycling mistakes happen because items are dirty.")
        print("- Clean and dry items are better for recycling.")
    if ewaste_count >= 1:
        print("- E-waste should not go into the blue recycling bin.")
    if donate_count >= 1:
        print("- Reusing or donating items can reduce waste.")
    if ask_adult_count >= 1:
        print("- Some items are unsafe and children should ask adults for help.")

    if items_checked == 0:
        print("- You did not check any items yet.")
    elif eco_score >= 40:
        print("- Great job! You made many thoughtful recycling decisions.")
    else:
        print("- Keep practising. Recycling is easier when you learn the rules.")

    print("\nDesign Features Demonstrated:")
    print("- Larger recycling knowledge database")
    print("- Rule-based AI decision making")
    print("- Simple child-friendly follow-up questions")
    print("- Explanation engine")
    print("- Eco scoring system")
    print("- Safety warnings")
    print("- Final learning analytics report")


# ============================================================
# Main Program
# ============================================================

while True:
    print_box("CHECK AN ITEM")

    item = input("Type an item name, or type 'quit' to finish: ").lower().strip()

    if item == "quit":
        break

    if item == "":
        print("Please type an item name.")

    else:
        items_checked += 1

        if item in items:
            classify_known_item(item, items[item])
        else:
            classify_unknown_item(item)

show_final_report()