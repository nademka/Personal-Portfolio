import json
import os
import requests

personal_data = {
        "name": "Nadem Kowsar Alam",
        "role": "Outreach Assistant",
        "skills": ["Python", "Azure", "APIs", "Workshop Delivery"],
        "certification": ["AZ-900 (In Progress)"],
        "projects": ["AI summariser for neurdivergent individuals"],
        "languages": ["English", "Bengali", "Hindi", "French", "Arabic"],
        "learning_goals" : [
                {"goal": "AZ-900 Certification", "progress": "70", "deadline": "30-11-2025"},
                {"goal": "Python API Skills", "progress": "30", "deadline": "31-12-2025"},
                {"goal": "Azure Solutions Architect", "progress": "5", "deadline": "31-01-2026"},
                {"goal": "Infrastructure as a Code", "progress": "5", "deadline": "31-02-2026"}
        ]
}

def check_api_health():
        print("== API Health Check ==")

        # List of APIs to check
        apis_to_check = {
                "GitHub API": "https://api.github.com",
                "JSONPlaceholder": "https://jsonplaceholder.typicode.com/posts/1",
                "Weather API (OpenWeather)": "https://api.openweathermap.org/data/2.5/weather?q=London&appid=demo"  # This will fail intentionally
        }

        for api_name, api_url in apis_to_check.items():
                try:
                        print(f"Checking {api_name}...", end="")
                        response = requests.get(api_url, timeout=5)

                        if response.status_code == 200:
                                print("✅ ONLINE")
                        else:
                                print(f"❌ OFFLINE (Status: {response.status_code})")
                
                except requests.exceptions.Timeout:
                        print(f"❌ TIMEOUT")
                except requests.exceptions.ConnectionError:
                        print(f"❌ Connection Error")
                except Exception as e:
                        print(f"❌ Error: {e}")


def progress_bars():
        print("\n== Skills Progress Bars ==")

        skills_progress = {
        "Python": 65,
        "Azure Fundamentals": 70,
        "APIs": 40,
        "AI/ML Projects": 60,
        "Cloud Concepts": 75
        }

        for skill, progress in skills_progress.items():
                # Create a simple progress bar
                bars = "█" * (progress // 10)
                spaces = " " * (10 - (progress // 10))
                print(f"{skill:20} [{bars}{spaces}] {progress}%")

def export_to_json():
        """"Export personal data to JSON file"""
        file_name = "my_cv_data.json"
        try:
                with open(file_name, 'w') as file:
                        json.dump(personal_data, file, indent=2)
                print(f"✅ Data successfully exported to {file_name}")
        except Exception as e:
                print(f"❌ Error exporting data: {e}")  

def export_skills_to_text():
        """Export skills to a text file for job applications"""
        file_name = 'myskills.txt'
        try:
                with open(file_name, 'w') as file:
                        file.write('== My Technical Skills ==\n')
                        tech_skills = [skills for skills in personal_data['skills'] if skills in ['Python', 'APIs', 'Azure']]
                        for skill in tech_skills:
                                file.write(f"{skill}\n")

                        file.write('== My Soft Skills ==\n')
                        soft_skills = [skills for skills in personal_data['skills'] if skills in ['Workshop Delivery']]
                        for skill in soft_skills:
                                file.write(f"{skill}\n")
        except Exception as e:
                print(f"❌ Error exporting skills: {e}")

def display_CV_summary():
        print(f"\n== CV Summary ==")
        print(f"Name: {personal_data['name']}")
        print(f"Role: {personal_data['role']}")
        print(f"Skills: {", ".join(personal_data['skills'])}")
        print(f"Certifications: {", ".join(personal_data['certification'])}")
        print(f"Projects: {", ".join(personal_data["projects"])}")
        print(f"Languages: {", ".join(personal_data["languages"])}")

def display_skills_analysis():
        tech_skills = [skill for skill in personal_data['skills'] if skill in ['Python', 'Azure', 'APIs']]
        soft_skills = [skill for skill in personal_data['skills'] if skill not in ['Python', 'Azure', 'APIs']]

        # All the skills analysis output
        print(f"Tech Skills: {', '.join(tech_skills)}")
        print(f"Soft Skills: {', '.join(soft_skills)}")
        print(f"Total Skills: {', '.join(personal_data['skills'])}")

def display_learning_progress():
        print(f"\n == Learning Progress ==")
        total_goals = len(personal_data["learning_goals"])
        total_completed_goals = sum(1 for goal in personal_data["learning_goals"] if int(goal['progress']) >= 100)

        print(f'Completed goals: {total_completed_goals}/{total_goals}')

        for i, goals in enumerate(personal_data["learning_goals"], 1):
                status = "✅" if int(goals['progress']) >= 100 else "🔄"
                print(f'{i}. {status} {goals['goal']}: {goals['progress']}% (Due: {goals['deadline']})')

        # Calculate overall progress
        total_progress_perctg = sum(int(goal['progress']) for goal in personal_data['learning_goals'])
        progress_average = total_progress_perctg/total_goals
        print(f"Overall progress: {progress_average}%")

def main():
        print('=== Personal Data Dashboard ===')
        print('1. View my CV Summary')
        print('2. Skills Analysis')
        print('3. Learning Progress')
        print('4. Skills Progress Bar')
        print('5. API health check')
        print('6. Export Data')
        print('7. Exit')

        choice = input('Choose from options 1-7: ')

        if choice == '1':
                display_CV_summary() 
        elif choice == '2':
                display_skills_analysis()
        elif choice == '3':
                display_learning_progress()
        elif choice == '4':
                progress_bars()
        elif choice == '5':
                check_api_health()
        elif choice == '6':
                print('a. Export data into json\n')
                print('b. Export data into txt\n')
                choice = input('== Chose from the options above ==\n')
                if choice.lower() == 'a':
                        export_to_json()
                elif choice.lower() == 'b':
                        export_skills_to_text()
        elif choice == '7':
                print('Goodbye')
                running = False
        else:
                print('Invalid choice. Please try again')

if __name__ == "__main__":
        main()
        