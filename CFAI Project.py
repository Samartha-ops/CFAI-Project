import heapq

class HospitalAI:

    def __init__(self):

        # ==============================
        # CO1: Problem Representation
        # ==============================

        self.graph = {
            'Entrance': [('Reception', 2), ('Emergency', 4)],
            'Reception': [('Lab', 3), ('Ward', 5)],
            'Emergency': [('ICU', 2)],
            'Lab': [('Pharmacy', 2)],
            'Ward': [('ICU', 3), ('Pharmacy', 2)],
            'ICU': [('OperationTheatre', 2)],
            'Pharmacy': [('Exit', 3)],
            'OperationTheatre': [('Exit', 4)],
            'Exit': []
        }

        self.heuristic = {
            'Entrance': 10,
            'Reception': 8,
            'Emergency': 7,
            'Lab': 6,
            'Ward': 5,
            'ICU': 4,
            'Pharmacy': 3,
            'OperationTheatre': 2,
            'Exit': 0
        }

    # ==============================
    # CO2: A* Search
    # ==============================

    def a_star_search(self, start, goal):

        pq = []
        heapq.heappush(pq, (0, start))

        g_cost = {start: 0}
        parent = {start: None}

        while pq:

            _, current = heapq.heappop(pq)

            if current == goal:

                path = []

                while current is not None:
                    path.append(current)
                    current = parent[current]

                return path[::-1], g_cost[goal]

            for neighbor, cost in self.graph[current]:

                new_cost = g_cost[current] + cost

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                    g_cost[neighbor] = new_cost

                    f_cost = new_cost + self.heuristic[neighbor]

                    heapq.heappush(pq, (f_cost, neighbor))
                    parent[neighbor] = current

        return None, None

    # ==============================
    # CO3: CSP using Backtracking
    # ==============================

    def doctor_scheduling(self):

        doctors = ["Dr.A", "Dr.B", "Dr.C"]
        shifts = ["Morning", "Afternoon", "Night"]

        assignment = {}

        def backtrack(index):

            if index == len(shifts):
                return True

            shift = shifts[index]

            for doctor in doctors:

                if doctor not in assignment.values():

                    assignment[shift] = doctor

                    if backtrack(index + 1):
                        return True

                    del assignment[shift]

            return False

        backtrack(0)

        return assignment

    # ==============================
    # CO4: Minimax
    # ==============================

    def minimax(self, beds, depth, maximizing):

        if depth == 0 or beds <= 0:
            return beds

        if maximizing:

            best = -999

            for move in [1, 2]:
                best = max(
                    best,
                    self.minimax(
                        beds - move,
                        depth - 1,
                        False
                    )
                )

            return best

        else:

            best = 999

            for move in [1, 2]:
                best = min(
                    best,
                    self.minimax(
                        beds - move,
                        depth - 1,
                        True
                    )
                )

            return best

    # ==============================
    # CO5: Bayesian Inference
    # ==============================

    def bayesian_diagnosis(self):

        P_Disease = 0.10
        P_Fever_given_Disease = 0.80
        P_Fever = 0.20

        P_Disease_given_Fever = (
            P_Fever_given_Disease *
            P_Disease
        ) / P_Fever

        return P_Disease_given_Fever

    # ==============================
    # CO6: Integrated System
    # ==============================

    def integrated_system(self):

        print("\nRunning Complete AI Pipeline...\n")

        path, cost = self.a_star_search(
            "Entrance",
            "Exit"
        )

        print("A* Route:")
        print(" -> ".join(path))
        print("Cost:", cost)

        print("\nDoctor Scheduling:")
        schedule = self.doctor_scheduling()

        for shift, doctor in schedule.items():
            print(shift, ":", doctor)

        utility = self.minimax(
            beds=10,
            depth=3,
            maximizing=True
        )

        print("\nMinimax Utility:", utility)

        probability = self.bayesian_diagnosis()

        print(
            "\nDisease Probability:",
            round(probability, 2)
        )

        print("\nIntegrated AI Execution Completed!")

# ======================================
# MAIN PROGRAM
# ======================================

hospital = HospitalAI()

while True:

    print("\n===================================")
    print("      HOSPITAL AI ASSISTANT")
    print("===================================")

    print("1. Hospital Navigation (A*)")
    print("2. Doctor Scheduling (CSP)")
    print("3. Bed Allocation (Minimax)")
    print("4. Disease Prediction (Bayesian)")
    print("5. Run Complete AI System")
    print("0. Exit")

    choice = input("\nEnter Your Choice: ")

    # CO2
    if choice == "1":

        print("\nAvailable Locations:")
        for location in hospital.graph.keys():
            print("-", location)

        start = input("\nEnter Start Location: ")
        goal = input("Enter Destination: ")

        if start not in hospital.graph or goal not in hospital.graph:
            print("\nInvalid Location!")
        else:

            path, cost = hospital.a_star_search(
                start,
                goal
            )

            if path:
                print("\nOptimal Path:")
                print(" -> ".join(path))
                print("Total Cost:", cost)
            else:
                print("No Path Found!")

    # CO3
    elif choice == "2":

        schedule = hospital.doctor_scheduling()

        print("\nDoctor Schedule:")
        for shift, doctor in schedule.items():
            print(shift, ":", doctor)

    # CO4
    elif choice == "3":

        beds = int(
            input(
                "\nEnter Available Beds: "
            )
        )

        result = hospital.minimax(
            beds,
            depth=3,
            maximizing=True
        )

        print(
            "Best Utility Value:",
            result
        )

    # CO5
    elif choice == "4":

        probability = hospital.bayesian_diagnosis()

        print(
            "\nP(Disease | Fever) =",
            round(probability, 2)
        )

    # CO6
    elif choice == "5":

        hospital.integrated_system()

    elif choice == "0":

        print("\nThank You!")
        break

    else:

        print("\nInvalid Choice!")
