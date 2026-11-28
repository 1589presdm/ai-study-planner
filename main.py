from flask import Flask, request, jsonify
from EntryManager import EntryManager
from Entry import Entry
from pathlib import Path
import os
from ai_service import generate_plan
from google.genai import errors
from flask import render_template

BASE_DIR = Path(__file__).resolve().parent

class Config:
    DATA_DIR = Path(os.environ.get("DATA_DIR", BASE_DIR / 'study_planer_data'))
    
app = Flask(__name__)
app.config.from_object(Config)
app.config['DATA_DIR'].mkdir(parents=True, exist_ok=True)


@app.get("/api/entries/")
def get_entries():
    entry_manager = EntryManager(data_path=app.config['DATA_DIR'])
    entry_manager.load()
    
    result = []
    
    for entry in entry_manager.entries:
        result.append(entry.json())

    return result

@app.post("/api/save_entries/")
def save_entries():
    data = request.get_json()
    if not isinstance(data, list) or len(data) == 0:
        return jsonify({ 'error': 'request body must be a non-empty JSON list of entries'}), 400
        
    entry_manager = EntryManager(data_path=app.config['DATA_DIR'])
    try:
        for entry in data:
                item = Entry.from_json(entry)
                entry_manager.entries.append(item)      
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    
    entry_manager.save()

    return jsonify({
        'status': 'saved',
        'count': len(entry_manager.entries)
    }), 200
    
@app.post("/api/generate_plan/")
def generate_content():
    data = request.get_json()
    if not isinstance(data, dict): 
        return jsonify({'error': 'Value must be a dictionary'}), 400
    if 'task' not in data:
        return jsonify({'error': 'key "task" is missing'}), 400
    if not isinstance(data['task'], str) or not data['task'].strip():
        return jsonify({'error': 'key "task" must be a non-empty str'}), 400

    try:
        generated_data = generate_plan(data['task'])
        plan = generated_data.json()
    except errors.APIError as e:
        return jsonify({'error': 'AI service is currently unvailavle'}), 503
    except ValueError as e:
        return jsonify({'error': str(e)}), 502
    
    return jsonify({
        'status': 'ok',
        'response': plan
    }), 200
    

@app.get('/')
def planner():
    return render_template('index.html')
    
    
if __name__ == "__main__":
    app.run()