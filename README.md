# GitHub Profile Scraper

This project extracts basic information from a GitHub profile using Python and Playwright and stores the data in Supabase.

## Profile Scraped

https://github.com/shantanujain18

## Extracted Information

* Username
* Name
* Bio
* Followers count
* Following count
* Number of repositories

## Technologies Used

* Python
* Playwright
* Supabase

## How to Run

1. Install dependencies

pip install -r requirements.txt

2. Install Playwright browser

playwright install

3. Add Supabase credentials in `.env`

SUPABASE_URL=your_project_url
SUPABASE_KEY=your_anon_public_key

4. Run the script

python scraper.py

## Assumptions

* GitHub profile page structure remains consistent
* Bio may not always exist

## Improvements

* Add error handling
* Support scraping multiple profiles
* Add logging and retry mechanisms
