class JapanTravelKnowledgeGraph:
    def __init__(self):
        self.graph = {}

    def add_triple(self, subject, predicate, obj):
        if subject not in self.graph:
            self.graph[subject] = []
        self.graph[subject].append((predicate, obj))

    def print_graph(self):
        for subject, relations in self.graph.items():
            for predicate, obj in relations:
                print(f"[{subject}] --({predicate})--> [{obj}]")

kg = JapanTravelKnowledgeGraph()

kg.add_triple("Tokyo", "has_cost_assessment", "High")
kg.add_triple("Tokyo", "offers_food", "Edomae Sushi")
kg.add_triple("Tokyo", "pairs_beverage", "Daiginjo Sake")
kg.add_triple("Tokyo", "has_attraction", "Tokyo Skytree")

kg.add_triple("Kyoto", "has_cost_assessment", "Medium-High")
kg.add_triple("Kyoto", "offers_food", "Kaiseki Ryori")
kg.add_triple("Kyoto", "pairs_beverage", "Uji Matcha")
kg.add_triple("Kyoto", "has_attraction", "Fushimi Inari Shrine")

kg.add_triple("Hokkaido", "has_cost_assessment", "Medium")
kg.add_triple("Hokkaido", "offers_food", "Miso Ramen")
kg.add_triple("Hokkaido", "pairs_beverage", "Sapporo Beer")
kg.add_triple("Hokkaido", "has_attraction", "Asahiyama Zoo")

kg.print_graph()