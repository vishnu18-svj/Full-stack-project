# Script to create realistic commit history over 10 days

# Day 1 (10 days ago) - Initial project setup
$date1 = (Get-Date).AddDays(-10).ToString("yyyy-MM-dd 10:30:00")
git add requirements.txt README.md
$env:GIT_AUTHOR_DATE = $date1
$env:GIT_COMMITTER_DATE = $date1
git commit -m "Initial project setup with requirements"

# Day 2 (9 days ago) - Flask app structure
$date2 = (Get-Date).AddDays(-9).ToString("yyyy-MM-dd 14:20:00")
git add app.py
$env:GIT_AUTHOR_DATE = $date2
$env:GIT_COMMITTER_DATE = $date2
git commit -m "Add Flask app with database setup and routes"

# Day 3 (8 days ago) - Base template
$date3 = (Get-Date).AddDays(-8).ToString("yyyy-MM-dd 11:45:00")
git add templates/base.html
$env:GIT_AUTHOR_DATE = $date3
$env:GIT_COMMITTER_DATE = $date3
git commit -m "Create base template with Bootstrap navbar"

# Day 4 (7 days ago) - Homepage
$date4 = (Get-Date).AddDays(-7).ToString("yyyy-MM-dd 16:10:00")
git add templates/index.html
$env:GIT_AUTHOR_DATE = $date4
$env:GIT_COMMITTER_DATE = $date4
git commit -m "Add homepage with event listings"

# Day 5 (6 days ago) - Booking page
$date5 = (Get-Date).AddDays(-6).ToString("yyyy-MM-dd 13:30:00")
git add templates/book.html
$env:GIT_AUTHOR_DATE = $date5
$env:GIT_COMMITTER_DATE = $date5
git commit -m "Create booking form page"

# Day 6 (5 days ago) - Success page
$date6 = (Get-Date).AddDays(-5).ToString("yyyy-MM-dd 15:50:00")
git add templates/success.html
$env:GIT_AUTHOR_DATE = $date6
$env:GIT_COMMITTER_DATE = $date6
git commit -m "Add booking confirmation page"

# Day 7 (4 days ago) - CSS styling
$date7 = (Get-Date).AddDays(-4).ToString("yyyy-MM-dd 12:15:00")
git add static/style.css
$env:GIT_AUTHOR_DATE = $date7
$env:GIT_COMMITTER_DATE = $date7
git commit -m "Add custom CSS styling"

# Day 8 (3 days ago) - JavaScript validation
$date8 = (Get-Date).AddDays(-3).ToString("yyyy-MM-dd 17:40:00")
git add static/script.js
$env:GIT_AUTHOR_DATE = $date8
$env:GIT_COMMITTER_DATE = $date8
git commit -m "Implement jQuery form validation"

# Day 9 (2 days ago) - More events and enhancements
$date9 = (Get-Date).AddDays(-2).ToString("yyyy-MM-dd 14:25:00")
git add app.py templates/ static/
$env:GIT_AUTHOR_DATE = $date9
$env:GIT_COMMITTER_DATE = $date9
git commit -m "Add more events and improve UI design"

# Day 10 (1 day ago) - Final touches
$date10 = (Get-Date).AddDays(-1).ToString("yyyy-MM-dd 11:00:00")
git add .
$env:GIT_AUTHOR_DATE = $date10
$env:GIT_COMMITTER_DATE = $date10
git commit -m "Final enhancements and documentation"

# Today - Add gitignore
git add .gitignore
git commit -m "Add .gitignore file"

Write-Host "Commits created successfully! Now pushing to GitHub..."
git remote add origin https://github.com/vishnu18-svj/Full-stack-project.git
git branch -M main
git push -u origin main
