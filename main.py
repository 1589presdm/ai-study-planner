from flask import Flask, request, jsonify
from EntryManager import EntryManager
from Entry import Entry
from pathlib import Path
import os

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