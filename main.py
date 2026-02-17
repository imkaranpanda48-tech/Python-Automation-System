#taking runtime deatils checks and validates it
from automation.data_cleaning import take_user_input


def save_data(user_data):
    with open("data.txt", "a") as file:
        file.write(
            f"{user_data['name']}, {user_data['email']}, {user_data['age']}\n"
        )


def main():
    print("🔹 User Registration System 🔹")

    user_data = take_user_input()

    if user_data:
        save_data(user_data)
        print("✅ Data saved successfully")
    else:
        print("⚠️ Data not saved due to validation errors")


if __name__ == "__main__":
    main()


#for CSV files cleaned data will be created after validating
"""
from automation.data_cleaning import clean_data

INPUT_FILE = "data/input_data.csv"
OUTPUT_FILE = "data/cleaned_data.csv"

def main():
    try:
        clean_data(INPUT_FILE, OUTPUT_FILE)
    except Exception as e:
        print("❌ Error occurred:", e)


if __name__ == "__main__":
    main()
"""