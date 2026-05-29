import random

knowledge_base = {
    "Tokyo": {
        "ontology": {
            "Beverage": ["Daiginjo Sake", "Matcha Latte"],
            "Cost Assessment": "High"
        },
        "places": [
            ("Senso-ji Temple", 0),
            ("Shibuya Crossing", 0),
            ("Tokyo Skytree", 2100),
            ("Meiji Shrine", 0)
        ],
        "foods": [
            "Edomae Sushi",
            "Tsukimen Ramen",
            "Tempura",
            "Yakitori"
        ],
        "hotels": {
            "Low": 5000,
            "Medium": 9000,
            "High": 20000
        }
    },
    "Kyoto": {
        "ontology": {
            "Beverage": ["Uji Matcha", "Junmai Ginjo Sake"],
            "Cost Assessment": "Medium-High"
        },
        "places": [
            ("Kinkaku-ji", 500),
            ("Fushimi Inari Shrine", 0),
            ("Arashiyama Bamboo Grove", 0),
            ("Nijo Castle", 1300)
        ],
        "foods": [
            "Kaiseki Ryori",
            "Yudofu",
            "Matcha Parfait",
            "Soba"
        ],
        "hotels": {
            "Low": 4500,
            "Medium": 8000,
            "High": 18000
        }
    },
    "Hokkaido": {
        "ontology": {
            "Beverage": ["Sapporo Beer", "Local Nikka Whisky"],
            "Cost Assessment": "Medium"
        },
        "places": [
            ("Otaru Canal", 0),
            ("Shikotsu-Toya National Park", 0),
            ("Asahiyama Zoo", 1000),
            ("Odori Park", 0)
        ],
        "foods": [
            "Ghengis Khan BBQ",
            "Miso Ramen",
            "Fresh King Crab",
            "Soup Curry"
        ],
        "hotels": {
            "Low": 4000,
            "Medium": 7500,
            "High": 16000
        }
    }
}

city = input("Enter Japanese city (Tokyo/Kyoto/Hokkaido): ").title()
days = int(input("Number of days: "))
max_budget_tier = input("Your budget tier constraint (Low/Medium/High): ").title()
allocated_budget = int(input("Total budget allocation in INR: "))

if city not in knowledge_base:
    print("Location data unavailable in existing Knowledge Bases.")
else:
    data = knowledge_base[city]
    kb_cost_tier = data["ontology"]["Cost Assessment"]
    
    if max_budget_tier == "Low" and kb_cost_tier == "High":
        print("Plan rejected: Location cost tier exceeds your budget constraints.")
    else:
        hotel_cost = data["hotels"][max_budget_tier] * days
        food_cost = 2500 * days
        
        itinerary = []
        selected_places = set()
        
        for day in range(days):
            available_places = [p for p in data["places"] if p[0] not in selected_places]
            if not available_places:
                selected_places.clear()
                available_places = data["places"]
                
            place = random.choice(available_places)
            selected_places.add(place[0])
            food = random.choice(data["foods"])
            beverage = random.choice(data["ontology"]["Beverage"])
            
            itinerary.append({
                "day": day + 1,
                "place": place[0],
                "ticket": place[1],
                "food": food,
                "beverage": beverage
            })
            
        attraction_cost = sum(item["ticket"] for item in itinerary)
        total_cost = hotel_cost + food_cost + attraction_cost
        
        print("\n----- PERSONALIZED JAPAN TOUR PLAN -----")
        print("Destination:", city)
        print("Knowledge Base Cost Tier:", kb_cost_tier)
        print("Selected Hotel Tier:", max_budget_tier)
        
        for item in itinerary:
            print()
            print(f"Day {item['day']}:")
            print("  Recommended Sightseeing:", item["place"])
            print("  Ticket Cost:", item["ticket"])
            print("  Local Dining Suggestion:", item["food"])
            print("  Cultural Beverage Pairing:", item["beverage"])
            
        print("\nEstimated Cost Breakdown")
        print("Hotel Accommodations:", hotel_cost)
        print("Food & Dining Allowance:", food_cost)
        print("Attractions & Admissions:", attraction_cost)
        print("Total Calculated Cost:", total_cost)
        
        if total_cost <= allocated_budget:
            print("Status: Plan fits perfectly within specified financial budget.")
        else:
            print("Status: Warning - Calculated cost exceeds the allocated budget.")