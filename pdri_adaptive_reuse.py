import time


class PDRIAssessor:
    def __init__(self):
        self.project_name = ""
        self.total_score = 0
        # The paper notes a comprehensive study is needed to determine exact weights.
        # For this prototype, we will use an unweighted 1-5 scale.
        self.categories = {
            "Basis of Project Decision": [
                "Justification of business strategy in terms of a circular economy",
                "Evaluation of social and environmental factors",
            ],
            "Basis of Design": [
                "Retrieval of existing design documentation",
                "Analysis of the current physical conditions of the building",
                "Verification of existing condition's compliance with updated codes",
            ],
            "Recovery of Value": [
                "Planning for selective disassembly",
                "Cost-benefit analysis for disassembly and demolition planning",
                "Design for repair, reuse, remanufacturing, or recycling",
            ],
            "Execution Approach": [
                "Incorporation of green design construction techniques",
                "Valuation of net environmental impacts from a lifecycle perspective",
            ],
        }

    def display_intro(self):
        print("================================================================")
        print("  Adaptive Reuse PDRI (Project Definition Rating Index) Assessor")
        print("  Based on Sanchez & Haas (2018) - Circular Economy Framework")
        print("================================================================")
        print("\nEvaluate each element on a scale of 1 to 5:")
        print(" 1 = Complete definition (Excellent)")
        print(" 2 = Minor deficiencies")
        print(" 3 = Some deficiencies")
        print(" 4 = Major deficiencies")
        print(" 5 = Incomplete or undefined (Poor)\n")

        self.project_name = input("Enter the name of the adaptive reuse project: ")
        print("\nStarting assessment...\n")

    def run_assessment(self):
        for category, elements in self.categories.items():
            print(f"\n--- {category.upper()} ---")
            for element in elements:
                while True:
                    try:
                        score = int(input(f"Score for '{element}': "))
                        if 1 <= score <= 5:
                            self.total_score += score
                            break
                        print("Please enter a number between 1 and 5.")
                    except ValueError:
                        print("Invalid input. Please enter a valid integer.")
            time.sleep(0.5)

    def generate_report(self):
        print("\n================================================================")
        print(f"  PDRI Assessment Report for: {self.project_name}")
        print("================================================================")

        max_possible_score = sum(len(elements) for elements in self.categories.values()) * 5
        min_possible_score = sum(len(elements) for elements in self.categories.values()) * 1

        print(f"Total PDRI Score: {self.total_score} (Range: {min_possible_score} - {max_possible_score})")

        print("\nAnalysis:")
        if self.total_score < (max_possible_score * 0.4):
            print("Status: EXCELLENT SCOPE DEFINITION.")
            print("The project is well-aligned with circular economy principles and ready for detailed design.")
        elif self.total_score < (max_possible_score * 0.7):
            print("Status: MODERATE SCOPE DEFINITION.")
            print("Some circular building principles need further planning before execution.")
        else:
            print("Status: POOR SCOPE DEFINITION.")
            print("High risk. Significant pre-project planning is required to address adaptive reuse constraints.")


if __name__ == "__main__":
    app = PDRIAssessor()
    app.display_intro()
    app.run_assessment()
    app.generate_report()
