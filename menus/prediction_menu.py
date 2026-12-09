from service.prediction_service import predict_project_risk


def prediction_menu():
    while True:
        print("\n====== AI Prediction ======")
        print("1. Predict Project Completion & Delay Risk")
        print("2. Back")

        choice = input("\nEnter Choice : ").strip()

        if choice == "1":
            proj_id = input("Enter Project ID to Analyze : ").strip()
            if proj_id.isdigit():
                predict_project_risk(int(proj_id))
            else:
                print("Invalid Project ID.")
        elif choice == "2":
            break
        else:
            print("\nInvalid Choice!")