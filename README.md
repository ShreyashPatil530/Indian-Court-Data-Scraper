# Indian Court Data Scraper

A comprehensive web application for scraping and managing case data from Indian High Courts and District Courts through the eCourts portal.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- **Case Search**: Search cases by number, type, and year
- **Multi-Court Support**: High Courts and District Courts
- **Detailed Information**: Parties, dates, status, history timeline
- **PDF Reports**: Download formatted case reports
- **Daily Causelists**: Fetch court schedules
- **Search History**: Track and reload previous searches
- **Responsive Design**: Mobile-friendly Bootstrap 5 interface
- **Database Storage**: SQLite for persistent data

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Case Details
![Case Details](screenshots/case-details.png)

## Tech Stack

- **Backend**: Flask 3.0.0, Selenium 4.15.2, BeautifulSoup4, SQLite3
- **Frontend**: Bootstrap 5.3.0, Font Awesome 6.4.0, JavaScript
- **PDF Generation**: FPDF 1.7.2

## Prerequisites

- Python 3.8+
- Chrome browser
- pip package manager

## Installation

Environment Variables
Create a .env file:
FLASK_ENV=production
DATABASE_PATH=database/database.db
PDF_OUTPUT_DIR=generated_pdfs
PORT=5000

Security Considerations

Implement user authentication for production use
Add CSRF protection for forms
Sanitize all user inputs
Use HTTPS in production
Implement request rate limiting
Regular security audits
Keep dependencies updated

Performance Optimization

Use database indexing for faster queries
Implement caching for frequently accessed data
Optimize Selenium wait times
Use connection pooling
Minimize DOM parsing operations

Acknowledgments

eCourts India for providing public access to court data
Flask framework and documentation
Bootstrap team for the UI framework
Selenium and BeautifulSoup communities
All contributors to this project

Support
Documentation
Full documentation available at: docs/README.md
Issues
Report bugs or request features: GitHub Issues
Contact

Author: Your Name
Email: your.email@example.com
GitHub: @yourusername
LinkedIn: Your Profile

Changelog
See CHANGELOG.md for version history
Project Status
Version: 1.0.0
Status: Active Development
Last Updated: January 2025

Made with ⚖️ for the Indian Legal Community
Star this repo if you find it useful! ⭐
