"""
=========================================================
Optimization Service
=========================================================

Acts as a single interface for all optimization modules.

Modules:
- Workforce Optimizer
- Workload Balancer
- Deadline Predictor
- Hiring Recommender
"""

from optimization.optimizer import WorkforceOptimizer
from optimization.workload_balancer import WorkloadBalancer
from optimization.deadline_predictor import DeadlinePredictor
from optimization.hiring_recommender import HiringRecommender

"""
class OptimizationService:

    def __init__(self):

        self.optimizer = WorkforceOptimizer()

        self.workload = WorkloadBalancer()

        self.deadline = DeadlinePredictor()

        self.hiring = HiringRecommender()

    # --------------------------------------------------

    def optimize_project(self):

        project = int(input("\nEnter Project ID : "))

        self.optimizer.predict_confidence()

        self.optimizer.calculate_score()

        self.optimizer.optimize_project(project)

    # --------------------------------------------------

    def optimize_all(self):

        self.optimizer.predict_confidence()

        self.optimizer.calculate_score()

        self.optimizer.optimize_all_projects()

    # --------------------------------------------------

    def balance_workload(self):

        self.workload.workload_summary()

        self.workload.redistribute()

    # --------------------------------------------------

    def predict_deadlines(self):

        self.deadline.recommendations()

    # --------------------------------------------------

    def hiring_analysis(self):

        self.hiring.recommendation()

        self.hiring.department_analysis()

        self.hiring.project_analysis()


if __name__ == "__main__":

    service = OptimizationService()

    while True:

        print("\n========================================")
        print(" AI Workforce Optimization")
        print("========================================")

        print("1. Optimize One Project")
        print("2. Optimize All Projects")
        print("3. Balance Workload")
        print("4. Deadline Prediction")
        print("5. Hiring Recommendation")
        print("6. Exit")

        choice = input("\nEnter Choice : ")

        if choice == "1":
            service.optimize_project()

        elif choice == "2":
            service.optimize_all()

        elif choice == "3":
            service.balance_workload()

        elif choice == "4":
            service.predict_deadlines()

        elif choice == "5":
            service.hiring_analysis()

        elif choice == "6":
            break

        else:
            print("Invalid Choice")
"""

"""
=========================================================
Optimization Service
=========================================================

Acts as a single interface for all optimization modules.

Modules:
- Workforce Optimizer
- Workload Balancer
- Deadline Predictor
- Hiring Recommender
"""

from optimization.optimizer import WorkforceOptimizer
from optimization.workload_balancer import WorkloadBalancer
from optimization.deadline_predictor import DeadlinePredictor
from optimization.hiring_recommender import HiringRecommender


class OptimizationService:

    def __init__(self):

        self.optimizer = WorkforceOptimizer()

        self.workload = WorkloadBalancer()

        self.deadline = DeadlinePredictor()

        self.hiring = HiringRecommender()

    # --------------------------------------------------

    def optimize_project(self):

        try:
            project_input = input("\nEnter Project ID : ").strip()
            if not project_input.isdigit():
                print("Error: Project ID must be a number.")
                return
            project = int(project_input)

            self.optimizer.predict_confidence()

            self.optimizer.calculate_score()

            self.optimizer.optimize_project(project)
        except Exception as e:
            print(f"Optimization error: {e}")

    # --------------------------------------------------

    def optimize_all(self):

        self.optimizer.predict_confidence()

        self.optimizer.calculate_score()

        self.optimizer.optimize_all_projects()

    # --------------------------------------------------

    def balance_workload(self):

        self.workload.workload_summary()

        self.workload.redistribute()

    # --------------------------------------------------

    def predict_deadlines(self):

        self.deadline.recommendations()

    # --------------------------------------------------

    def hiring_analysis(self):

        self.hiring.recommendation()

        self.hiring.department_analysis()

        self.hiring.project_analysis()


# =========================================================
# Wrapper Functions for External Menus & Imports
# =========================================================

# Singleton instance to reuse across menu calls
#_service_instance = OptimizationService()

_service_instance = None

def get_optimization_service():
    global _service_instance
    if _service_instance is None:
        _service_instance = OptimizationService()
    return _service_instance


def run_workload_optimization():
    """Entry point called by menus/optimization_menu.py"""
    get_optimization_service().balance_workload()


def optimize_one_project():
    get_optimization_service().optimize_project()


def optimize_all_projects():
    get_optimization_service().optimize_all()


def predict_project_deadlines():
    get_optimization_service().predict_deadlines()


def run_hiring_recommendations():
    get_optimization_service().hiring_analysis()


if __name__ == "__main__":

    service = _service_instance

    while True:

        print("\n========================================")
        print(" AI Workforce Optimization")
        print("========================================")

        print("1. Optimize One Project")
        print("2. Optimize All Projects")
        print("3. Balance Workload")
        print("4. Deadline Prediction")
        print("5. Hiring Recommendation")
        print("6. Exit")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            service.optimize_project()

        elif choice == "2":
            service.optimize_all()

        elif choice == "3":
            service.balance_workload()

        elif choice == "4":
            service.predict_deadlines()

        elif choice == "5":
            service.hiring_analysis()

        elif choice == "6":
            break

        else:
            print("Invalid Choice")