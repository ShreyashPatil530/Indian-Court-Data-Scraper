from flask import Flask, render_template, request, jsonify, send_file
from scraper.highcourt_scraper import HighCourtScraper
from scraper.districtcourt_scraper import DistrictCourtScraper
from pdf_generator.generate_pdf import PDFGenerator
import sqlite3
from datetime import datetime
import json
import os

app = Flask(__name__)

# Database initialization
def init_db():
    conn = sqlite3.connect('database/database.db')
    c = conn.cursor()
    
    # Create queries table
    c.execute('''CREATE TABLE IF NOT EXISTS queries
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  case_type TEXT,
                  case_number TEXT,
                  year INTEGER,
                  court_type TEXT,
                  query_date TIMESTAMP,
                  raw_response TEXT,
                  parsed_data TEXT)''')
    
    # Create case_data table
    c.execute('''CREATE TABLE IF NOT EXISTS case_data
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  case_number TEXT UNIQUE,
                  parties_petitioner TEXT,
                  parties_respondent TEXT,
                  filing_date TEXT,
                  next_hearing_date TEXT,
                  case_status TEXT,
                  court_type TEXT,
                  last_updated TIMESTAMP)''')
    
    # Create causelist table
    c.execute('''CREATE TABLE IF NOT EXISTS causelist
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  date TEXT,
                  court_type TEXT,
                  court_name TEXT,
                  causelist_data TEXT,
                  downloaded_at TIMESTAMP)''')
    
    conn.commit()
    conn.close()

# Save query to database
def save_query(case_type, case_number, year, court_type, raw_response, parsed_data):
    conn = sqlite3.connect('database/database.db')
    c = conn.cursor()
    c.execute('''INSERT INTO queries 
                 (case_type, case_number, year, court_type, query_date, raw_response, parsed_data)
                 VALUES (?, ?, ?, ?, ?, ?, ?)''',
              (case_type, case_number, year, court_type, 
               datetime.now(), json.dumps(raw_response), json.dumps(parsed_data)))
    conn.commit()
    conn.close()

# Save case data to database
def save_case_data(case_data):
    conn = sqlite3.connect('database/database.db')
    c = conn.cursor()
    c.execute('''INSERT OR REPLACE INTO case_data 
                 (case_number, parties_petitioner, parties_respondent, 
                  filing_date, next_hearing_date, case_status, court_type, last_updated)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
              (case_data['case_number'], 
               case_data['parties']['petitioner'],
               case_data['parties']['respondent'],
               case_data['filing_date'],
               case_data['next_hearing_date'],
               case_data['status'],
               case_data['court_type'],
               datetime.now()))
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_case():
    try:
        data = request.get_json()
        case_type = data.get('case_type')
        case_number = data.get('case_number')
        year = data.get('year')
        court_type = data.get('court_type')
        
        if not all([case_type, case_number, year, court_type]):
            return jsonify({'error': 'All fields are required'}), 400
        
        # Choose scraper based on court type
        if court_type == 'high':
            scraper = HighCourtScraper()
        else:
            scraper = DistrictCourtScraper()
        
        # Scrape case data
        raw_response, parsed_data = scraper.scrape_case(case_type, case_number, year)
        
        # Save to database
        save_query(case_type, case_number, year, court_type, raw_response, parsed_data)
        save_case_data(parsed_data)
        
        return jsonify({
            'success': True,
            'data': parsed_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    try:
        data = request.get_json()
        case_data = data.get('case_data')
        
        pdf_gen = PDFGenerator()
        pdf_path = pdf_gen.generate_case_pdf(case_data)
        
        return send_file(pdf_path, as_attachment=True, download_name=f"case_{case_data['case_number'].replace('/', '_')}.pdf")
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download_causelist', methods=['POST'])
def download_causelist():
    try:
        data = request.get_json()
        court_type = data.get('court_type')
        date = data.get('date', datetime.now().strftime('%Y-%m-%d'))
        
        # Choose scraper based on court type
        if court_type == 'high':
            scraper = HighCourtScraper()
        else:
            scraper = DistrictCourtScraper()
        
        causelist_data = scraper.download_causelist(date)
        
        # Save to database
        conn = sqlite3.connect('database/database.db')
        c = conn.cursor()
        c.execute('''INSERT INTO causelist (date, court_type, court_name, causelist_data, downloaded_at)
                     VALUES (?, ?, ?, ?, ?)''',
                  (date, court_type, causelist_data['court_name'], 
                   json.dumps(causelist_data['cases']), datetime.now()))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'data': causelist_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history', methods=['GET'])
def get_history():
    try:
        conn = sqlite3.connect('database/database.db')
        c = conn.cursor()
        c.execute('SELECT * FROM queries ORDER BY query_date DESC LIMIT 50')
        rows = c.fetchall()
        conn.close()
        
        history = []
        for row in rows:
            history.append({
                'id': row[0],
                'case_type': row[1],
                'case_number': row[2],
                'year': row[3],
                'court_type': row[4],
                'query_date': row[5]
            })
        
        return jsonify({'success': True, 'history': history})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Create database folder if not exists
    os.makedirs('database', exist_ok=True)
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)