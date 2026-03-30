# Kotlin Education Landscape

This repository contains two projects focused on analyzing and collecting Kotlin education resources from various platforms.

## Projects

### 1. Kotlin-Education-Landscape-official
A Python-based web application for managing and visualizing official Kotlin courses and educational resources.

**Features:**
- Web dashboard with interactive charts and maps
- HTTP server for serving the dashboard and handling data saves
- Processes course data from CSV files and JSON
- Supports manual course entries

**Technologies:**
- Python
- HTML/CSS/JavaScript
- Chart.js for visualizations
- Leaflet for maps

**Setup:**
1. Navigate to the `Kotlin-Education-Landscape-official` directory
2. Run `python server.py`
3. Open `http://localhost:8000/dashboard.html` in your browser

**Screenshots:**
![Dashboard 0](screenshots/dashboard0.png)
![Dashboard 1](screenshots/dashboard1.png)
![Dashboard 2](screenshots/dashboard2.png)
![Dashboard 3](screenshots/dashboard3.png)
![Map](screenshots/map.png)

**Dashboard Functionality:**
The dashboard provides a comprehensive view of Kotlin education resources with three main sections:

- **Analytics Overview**: Displays key statistics (total courses, countries reached, platforms) and interactive charts showing distribution by focus area, top countries, regional breakdown, and academic levels using Chart.js.

- **Research Data Table**: A searchable and filterable table of all courses with options to filter by category, level, and source. Users can add new courses manually via a modal form and export data to JSON or CSV formats.

- **Global Map**: An interactive Leaflet map visualizing course locations worldwide, allowing users to explore geographical distribution of Kotlin education resources.

The interface features a collapsible sidebar for navigation, responsive design for mobile devices, and real-time data updates.

### 2. Kotlin-Education-Landscape-udemy-coursera
A Node.js application that scrapes Kotlin courses from Udemy and Coursera platforms.

**Features:**
- Automated scraping of course data from Udemy and Coursera
- Saves results to CSV files
- Uses Puppeteer for browser automation with stealth plugins

**Technologies:**
- Node.js
- Puppeteer
- Puppeteer Extra with Stealth Plugin

**Setup:**
1. Navigate to the `Kotlin-Education-Landscape-udemy-coursera` directory
2. Run `npm install`
3. Run `npm start`

**Output:**
- `udemy.csv`: Scraped Udemy courses
- `coursera.csv`: Scraped Coursera courses

