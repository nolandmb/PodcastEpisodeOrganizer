Podcast Organizer

A Python-based tool to manage and track podcast episodes.
This application allows you to add, list, search, update, delete, and export podcast episodes in multiple formats.

Features

Add Episodes: Store episode details including number, title, movie title, recording date, publish date, status, and notes.

List Episodes: Display all stored episodes in a readable format.

Search Episodes: Search by episode number, title, or movie title.

Update Episodes: Modify any field of a selected episode.

Delete Episodes: Remove episodes from your database safely with confirmation.

Export Episodes: Export episodes in TXT, CSV, or PDF format.

Persistent Storage: All data is stored in a JSON file (episodes.json) for easy retrieval.

Installation

Clone the repository:

git clone https://github.com/yourusername/podcast-organizer.git
cd podcast-organizer

Install dependencies (only required for PDF export):

pip install fpdf
Usage

Run the main application:

python main.py

You will see a menu with options:

Add episode

List episodes

Search episodes

Update episode

Delete episode

Export episodes

Exit

Follow the on-screen prompts to manage your podcast episodes.

Export Options

TXT: Plain text file, readable on any device.

CSV: Structured file for Excel, Google Sheets, or databases.

PDF: Printable, formatted report (requires fpdf).

The program will prompt for a filename and save in the chosen format.

File Structure
podcast-organizer/
├─ main.py          # Main application
├─ episodes.json    # JSON file storing podcast episodes
├─ README.md        # This README file
Notes

Episode data is stored in episodes.json. If this file does not exist, the program will create it automatically when adding your first episode.

Long text fields in PDF exports are wrapped automatically to avoid formatting errors.

This project uses Python 3.6+.

License

This project is open-source and available under the MIT License.