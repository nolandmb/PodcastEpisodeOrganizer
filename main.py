import json
import os
from fpdf import FPDF
import textwrap

#prints main menu to the terminal and waits for the users selection
def menu():
    while True:
        print("""
Podcast Organizer
1. Add episode
2. List episodes
3. Search episodes
4. Update episode
5. Delete episode
6. Export episode
7. Exit""")
        main_selection = input("Choose On Option: ")
        load_selection(main_selection)
        
#loads the users selection from the main menu  
def load_selection(user_selection):
    match user_selection:
        case "1":
            add_episode()
        case "2":
            list_episodes()
        case "3":
            search_episodes()
        case "4":
            update_episode()
        case "5":
            delete_episode()
        case "6":
            export_episode()
        case "7":
            exit_app()
        case _:
            print("Invalid selection. Please choose a number from 1 to 7.")

#Adds a new episode to the ja=son file by asking for each element of 
#the json lest one at a time
def add_episode():
    print("Add episode selected.")
    episode_number = input("episode_number: ") 
    episode_title = input ("episode_title: ") 
    movie_title = input ("movie_title: ") 
    recording_date =input ("recording_date: ")
    publish_date = input ("publish_date: ")
    status = input("status: ") 
    notes = input("notes: ")
    episode = {
    "episode_number": episode_number,
    "episode_title": episode_title,
    "movie_title": movie_title,
    "recording_date": recording_date,
    "publish_date": publish_date,
    "status": status,
    "notes": notes
}       
    #Check to see if the json file exist if not create it
    if os.path.exists("episodes.json"):
        try:
            with open("episodes.json", "r") as json_file:
                file_data = json.load(json_file)
        except json.JSONDecodeError:
            file_data = []
    else:
        file_data = []

    file_data.append(episode)

    with open("episodes.json", "w") as json_file:
        json.dump(file_data, json_file, indent=4)

    print("Episode added successfully.")
    

#list the episode stored in the file. this also give all information for each episode
def list_episodes():
    print("List episodes selected.")
    if not os.path.exists("episodes.json"):
        print("No episodes found.")
        return

    try:
        with open("episodes.json", "r") as json_file:
            episodes = json.load(json_file)
    except json.JSONDecodeError:
        print("Error reading episodes file.")
        return
    #lets user know there are no episode saved if there are none
    if not episodes:
        print("No episodes saved yet.")
        return
    #this is where the episodes are printed to the terminal
    print("\nSaved Episodes:")
    print("-" * 50)
    for ep in episodes:
        print(f"Episode Number: {ep.get('episode_number', 'N/A')}")
        print(f"Episode Title: {ep.get('episode_title', 'N/A')}")
        print(f"Movie Title: {ep.get('movie_title', 'N/A')}")
        print(f"Recording Date: {ep.get('recording_date', 'N/A')}")
        print(f"Publish Date: {ep.get('publish_date', 'N/A')}")
        print(f"Status: {ep.get('status', 'N/A')}")
        print(f"Notes: {ep.get('notes', 'N/A')}")
        print("-" * 50)

    input("Press Enter to return to the menu...")

#this function displays any matches found from a user useing the search funtion    
def display_matches(matches):
    if not matches:
        print("No matching episodes found.")
        return
    #this prints the matches found
    print("\nMatching Episodes:")
    print("-" * 60)
    for ep in matches:
        print(f"Episode Number: {ep.get('episode_number', 'N/A')}")
        print(f"Episode Title: {ep.get('episode_title', 'N/A')}")
        print(f"Movie Title: {ep.get('movie_title', 'N/A')}")
        print(f"Recording Date: {ep.get('recording_date', 'N/A')}")
        print(f"Publish Date: {ep.get('publish_date', 'N/A')}")
        print(f"Status: {ep.get('status', 'N/A')}")
        print(f"Notes: {ep.get('notes', 'N/A')}")
        print("-" * 60)

#load episodes from json file for searches
def load_episodes():
    if not os.path.exists("episodes.json"):
        return []

    try:
        with open("episodes.json", "r") as json_file:
            data = json.load(json_file)
            if isinstance(data, list):
                return data
            return []
    except json.JSONDecodeError:
        return []
    
#find episode by number
def search_by_episode_number():
    search_term = input("Enter episode number: ").strip()
    episodes = load_episodes()
    matches = []

    #loop through episodes to find episode based on their episode number
    for ep in episodes:
        if search_term.lower() in ep.get("episode_number", "").lower():
            matches.append(ep)

    display_matches(matches)

#search for episodes by name
def search_by_episode_name():
    search_term = input("Enter episode name: ").strip()
    episodes = load_episodes()
    matches = []
    #loop through episodes to find episode based on their episode name
    #this eill even get partial matches
    for ep in episodes:
        if search_term.lower() in ep.get("episode_title", "").lower():
            matches.append(ep)

    display_matches(matches)

#search by movie title
def search_by_movie_title():
    search_term = input("Enter movie title: ").strip()
    episodes = load_episodes()
    matches = []

    #loop through episodes to find episode based on the movie title
    #this eill even get partial matches
    for ep in episodes:
        if search_term.lower() in ep.get("movie_title", "").lower():
            matches.append(ep)

    display_matches(matches)

#search by status
def search_by_status():
    print("Search by episode status")
    print("""
Choose the episode status to search:
1. uploaded
2. recorded
3. incomplete
""")
    status_selection = input("Please make your selection: ").strip()

    status_map = {
        "1": "uploaded",
        "2": "recorded",
        "3": "incomplete"
    }

    search_term = status_map.get(status_selection)

    if not search_term:
        print("Invalid status selection.")
        return

    episodes = load_episodes()
    matches = []

    #loop through episodes to find episode based on their episode status
    #this eill even get partial matches
    for ep in episodes:
        if ep.get("status", "").lower() == search_term.lower():
            matches.append(ep)

    display_matches(matches)

#search for an epiode. give the user a choice of how they want to search for an episode                
def search_episodes():
    print("Search episodes selected.")
    print("""
Choose your search option:
1. Episode number
2. Episode name
3. Movie title
4. Status
""")
    search_selection = input("Please make your selection: ").strip()

    match search_selection:
        case "1":
            search_by_episode_number()
        case "2":
            search_by_episode_name()
        case "3":
            search_by_movie_title()
        case "4":
            search_by_status()
        case _:
            print("Invalid selection.")
            
#find an episode by a spacific field uses the load episodes function            
def find_episodes_by_field(field_name, search_term):
    episodes = load_episodes()
    matches = []

    for ep in episodes:
        if search_term.lower() in ep.get(field_name, "").lower():
            matches.append(ep)

    return episodes, matches

#find episode by movie title
def search_by_movie_title():
    search_term = input("Enter movie title: ").strip()
    matches = find_episodes_by_field("movie_title", search_term)
    display_matches(matches)\

#save the episode        
def save_episodes(episodes):
    with open("episodes.json", "w") as json_file:
        json.dump(episodes, json_file, indent=4)
    
#function that allowes user to update an episode entry   
def update_episode():
    print("Update episode selected.")
    print("""
How would you like to find the episode?
1. Episode number
2. Episode title
3. Movie title
""")

    selection = input("Choose an option: ").strip()

    #find the episode that user want to update
    if selection == "1":
        search_term = input("Enter episode number: ").strip()
        episodes, matches = find_episodes_by_field("episode_number", search_term)
    elif selection == "2":
        search_term = input("Enter episode title: ").strip()
        episodes, matches = find_episodes_by_field("episode_title", search_term)
    elif selection == "3":
        search_term = input("Enter movie title: ").strip()
        episodes, matches = find_episodes_by_field("movie_title", search_term)
    else:
        print("Invalid selection.")
        return

    if not matches:
        print("No matching episodes found.")
        return

    display_matches(matches)

    if len(matches) == 1:
        episode_to_update = matches[0]
    else:
        chosen_number = input("Enter the episode number of the episode you want to update: ").strip()
        episode_to_update = None

        for ep in matches:
            if ep.get("episode_number", "") == chosen_number:
                episode_to_update = ep
                break

        if episode_to_update is None:
            print("Episode not found in matches.")
            return

    print("""
What option would you like to update?
1. Episode Number
2. Episode Title
3. Movie Title
4. Recording Date
5. Publish Date
6. Status
7. Notes
8. Main Menu
""")

    #select entry to update
    update_selection = input("Please make your selection: ").strip()

    #update info about episode 
    match update_selection:
        case "1":
            new_value = input("Enter new episode number: ").strip()
            episode_to_update["episode_number"] = new_value
        case "2":
            new_value = input("Enter new episode title: ").strip()
            episode_to_update["episode_title"] = new_value
        case "3":
            new_value = input("Enter new movie title: ").strip()
            episode_to_update["movie_title"] = new_value
        case "4":
            new_value = input("Enter new recording date: ").strip()
            episode_to_update["recording_date"] = new_value
        case "5":
            new_value = input("Enter new publish date: ").strip()
            episode_to_update["publish_date"] = new_value
        case "6":
            new_value = input("Enter new status: ").strip()
            episode_to_update["status"] = new_value
        case "7":
            new_value = input("Enter new notes: ").strip()
            episode_to_update["notes"] = new_value
        case "8":
            return
        case _:
            print("Invalid selection.")
            return
    #save update
    save_episodes(episodes)
    print("Episode updated successfully.")
              
    
#get rid of an episode
def delete_episode():
    print("Delete episode selected.")

    # --- Search once ---
    print("""
How would you like to find the episode?
1. Episode number
2. Episode title
3. Movie title
""")
    selection = input("Choose an option: ").strip()

    if selection == "1":
        search_term = input("Enter episode number: ").strip()
        episodes, matches = find_episodes_by_field("episode_number", search_term)
    elif selection == "2":
        search_term = input("Enter episode title: ").strip()
        episodes, matches = find_episodes_by_field("episode_title", search_term)
    elif selection == "3":
        search_term = input("Enter movie title: ").strip()
        episodes, matches = find_episodes_by_field("movie_title", search_term)
    else:
        print("Invalid selection.")
        return

    if not matches:
        print("No matching episodes found.")
        return

    # --- Show matches ---
    display_matches(matches)

    # --- Pick which episode to delete if multiple ---
    if len(matches) == 1:
        episode_to_delete = matches[0]
    else:
        chosen_number = input("Enter the episode number of the episode you want to delete: ").strip()
        episode_to_delete = None
        for ep in matches:
            if ep.get("episode_number", "") == chosen_number:
                episode_to_delete = ep
                break

        if episode_to_delete is None:
            print("Episode not found in matches.")
            return

    # --- Confirm and delete ---
    print(" ")
    confirm_delete = input("Are you sure you want to delete the above episode? y/n: ").strip().lower()
    if confirm_delete == "y":
        episodes.remove(episode_to_delete)
        save_episodes(episodes)
        print("Episode deleted successfully.")
    else:
        print("Deletion cancelled.")
            
            
#export episode information to a file maybe pdf maye text file. not sure yet
def export_episode():
    print("Export episode selected.")
    
    #name the file to be saved
    filename = input("Enter the filename (without extension): ").strip()
       
    # Choose format
    print("""
Choose export format:
1. TXT (plain text)
2. CSV (spreadsheet-friendly)
3. PDF (printable report)
""")
    format_selection = input("Enter the number of the format: ").strip()

    #load episode list to export
    episodes = load_episodes()
    
    if not episodes:
        print("No episodes to export.")
        return

    #save as a txt
    if format_selection == "1":  # TXT
        with open(f"{filename}.txt", "w", encoding="utf-8") as f:
            for ep in episodes:
                f.write(f"Episode Number: {ep.get('episode_number', 'N/A')}\n")
                f.write(f"Episode Title: {ep.get('episode_title', 'N/A')}\n")
                f.write(f"Movie Title: {ep.get('movie_title', 'N/A')}\n")
                f.write(f"Recording Date: {ep.get('recording_date', 'N/A')}\n")
                f.write(f"Publish Date: {ep.get('publish_date', 'N/A')}\n")
                f.write(f"Status: {ep.get('status', 'N/A')}\n")
                f.write(f"Notes: {ep.get('notes', 'N/A')}\n")
                f.write("-" * 40 + "\n")
        print(f"Episodes exported to {filename}.txt")

    #save as a csv
    elif format_selection == "2":  # CSV
        import csv
        with open(f"{filename}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["episode_number", "episode_title", "movie_title",
                                                   "recording_date", "publish_date", "status", "notes"])
            writer.writeheader()
            writer.writerows(episodes)
        print(f"Episodes exported to {filename}.csv")

    #save as a pdf
    elif format_selection == "3":  # PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        for ep in episodes:
            for field, label in [("episode_number","Episode Number"), 
                         ("episode_title","Episode Title"), 
                         ("movie_title","Movie Title"),
                         ("recording_date","Recording Date"),
                         ("publish_date","Publish Date"),
                         ("status","Status"),
                         ("notes","Notes")]:
                text = f"{label}: {ep.get(field,'N/A')}"
                wrapped = textwrap.wrap(text, width=90)  # adjust width for page
                for line in wrapped:
                    pdf.multi_cell(0, 8, line)
                    pdf.ln(5)
       
        pdf.output(f"{filename}.pdf")
        print(f"Episodes exported to {filename}.pdf")

    else:
        print("Invalid selection. Please choose 1, 2, or 3.")

#all done. this function closes the app
def exit_app():
    print("Exiting Podcast Organizer. Goodbye!")
    raise SystemExit

           
#main app function. this runs the whole thing
def main():
    menu()

if __name__ == "__main__":
    main()