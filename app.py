from flask import Flask, render_template_string, jsonify, request
import random
from datetime import datetime

app = Flask(__name__)

# DATA STORAGE
class FootballData:
    def __init__(self):
        self.live_matches = [
            {'id': 1, 'home': 'Manchester United', 'away': 'Chelsea FC', 'homeScore': 2, 'awayScore': 1, 'time': 67, 'status': 'LIVE', 'league': 'Premier League'},
            {'id': 2, 'home': 'Real Madrid', 'away': 'Barcelona', 'homeScore': 3, 'awayScore': 2, 'time': 82, 'status': 'LIVE', 'league': 'La Liga'},
            {'id': 3, 'home': 'Bayern Munich', 'away': 'Dortmund', 'homeScore': 1, 'awayScore': 0, 'time': 55, 'status': 'LIVE', 'league': 'Bundesliga'},
            {'id': 4, 'home': 'PSG', 'away': 'Lyon', 'homeScore': 2, 'awayScore': 2, 'time': 'HT', 'status': 'HT', 'league': 'Ligue 1'},
            {'id': 5, 'home': 'Juventus', 'away': 'AC Milan', 'homeScore': 0, 'awayScore': 1, 'time': 23, 'status': 'LIVE', 'league': 'Serie A'},
        ]
        
        self.news = [
            {'id': 1, 'category': 'transfer', 'icon': '📰', 'title': 'Top Striker Linked with Premier League Move', 
             'excerpt': 'European giants are reportedly preparing a massive bid for the prolific forward ahead of the summer transfer window.',
             'author': 'James Miller', 'time': '2 hours ago'},
            {'id': 2, 'category': 'match', 'icon': '🏆', 'title': 'Thrilling Derby Ends in Last-Minute Drama',
             'excerpt': 'A spectacular late goal sealed a dramatic victory in one of the season\'s most anticipated fixtures.',
             'author': 'Sarah Johnson', 'time': '5 hours ago'},
            {'id': 3, 'category': 'player', 'icon': '⭐', 'title': 'Rising Star Named Player of the Month',
             'excerpt': 'Young midfielder\'s exceptional performances earn prestigious award after outstanding month.',
             'author': 'Michael Chen', 'time': '1 day ago'},
            {'id': 4, 'category': 'analysis', 'icon': '📊', 'title': 'Tactical Breakdown: New Formation Revolutionizes Play',
             'excerpt': 'Expert analysis of how innovative tactical approach is changing the game at the highest level.',
             'author': 'David Martinez', 'time': '1 day ago'},
            {'id': 5, 'category': 'transfer', 'icon': '💬', 'title': 'Manager Discusses Championship Ambitions',
             'excerpt': 'Exclusive interview reveals strategic plans and ambitions for the remainder of the season.',
             'author': 'Emma Wilson', 'time': '2 days ago'},
            {'id': 6, 'category': 'match', 'icon': '🌍', 'title': 'World Cup Qualifying Campaign Kicks Off',
             'excerpt': 'National teams begin their journey toward the next World Cup with crucial qualifying matches.',
             'author': 'Alex Thompson', 'time': '3 days ago'}
        ]
        
        self.standings = {
            'premier': [
                {'pos': 1, 'team': 'Manchester City', 'icon': '🔴', 'p': 28, 'w': 21, 'd': 4, 'l': 3, 'gd': '+42', 'pts': 67},
                {'pos': 2, 'team': 'Liverpool', 'icon': '⚪', 'p': 28, 'w': 20, 'd': 5, 'l': 3, 'gd': '+38', 'pts': 65},
                {'pos': 3, 'team': 'Arsenal', 'icon': '⚫', 'p': 28, 'w': 19, 'd': 6, 'l': 3, 'gd': '+34', 'pts': 63},
                {'pos': 4, 'team': 'Chelsea', 'icon': '🔵', 'p': 28, 'w': 17, 'd': 7, 'l': 4, 'gd': '+28', 'pts': 58},
                {'pos': 5, 'team': 'Tottenham', 'icon': '⚪', 'p': 28, 'w': 16, 'd': 5, 'l': 7, 'gd': '+18', 'pts': 53},
                {'pos': 6, 'team': 'Manchester United', 'icon': '🔴', 'p': 28, 'w': 15, 'd': 6, 'l': 7, 'gd': '+12', 'pts': 51}
            ],
            'laliga': [
                {'pos': 1, 'team': 'Real Madrid', 'icon': '⚪', 'p': 28, 'w': 22, 'd': 3, 'l': 3, 'gd': '+45', 'pts': 69},
                {'pos': 2, 'team': 'Barcelona', 'icon': '🔴', 'p': 28, 'w': 20, 'd': 5, 'l': 3, 'gd': '+40', 'pts': 65},
                {'pos': 3, 'team': 'Atletico Madrid', 'icon': '🔴', 'p': 28, 'w': 18, 'd': 6, 'l': 4, 'gd': '+32', 'pts': 60},
                {'pos': 4, 'team': 'Sevilla', 'icon': '⚪', 'p': 28, 'w': 16, 'd': 7, 'l': 5, 'gd': '+22', 'pts': 55},
                {'pos': 5, 'team': 'Real Sociedad', 'icon': '🔵', 'p': 28, 'w': 15, 'd': 6, 'l': 7, 'gd': '+15', 'pts': 51},
                {'pos': 6, 'team': 'Villarreal', 'icon': '🟡', 'p': 28, 'w': 14, 'd': 7, 'l': 7, 'gd': '+10', 'pts': 49}
            ],
            'seriea': [
                {'pos': 1, 'team': 'Inter Milan', 'icon': '🔵', 'p': 28, 'w': 21, 'd': 4, 'l': 3, 'gd': '+38', 'pts': 67},
                {'pos': 2, 'team': 'AC Milan', 'icon': '🔴', 'p': 28, 'w': 19, 'd': 6, 'l': 3, 'gd': '+35', 'pts': 63},
                {'pos': 3, 'team': 'Juventus', 'icon': '⚫', 'p': 28, 'w': 18, 'd': 7, 'l': 3, 'gd': '+30', 'pts': 61},
                {'pos': 4, 'team': 'Napoli', 'icon': '🔵', 'p': 28, 'w': 17, 'd': 6, 'l': 5, 'gd': '+25', 'pts': 57},
                {'pos': 5, 'team': 'Roma', 'icon': '🔴', 'p': 28, 'w': 16, 'd': 5, 'l': 7, 'gd': '+18', 'pts': 53},
                {'pos': 6, 'team': 'Lazio', 'icon': '🔵', 'p': 28, 'w': 15, 'd': 6, 'l': 7, 'gd': '+15', 'pts': 51}
            ],
            'bundesliga': [
                {'pos': 1, 'team': 'Bayern Munich', 'icon': '🔴', 'p': 28, 'w': 23, 'd': 3, 'l': 2, 'gd': '+48', 'pts': 72},
                {'pos': 2, 'team': 'Dortmund', 'icon': '🟡', 'p': 28, 'w': 20, 'd': 5, 'l': 3, 'gd': '+42', 'pts': 65},
                {'pos': 3, 'team': 'RB Leipzig', 'icon': '⚪', 'p': 28, 'w': 18, 'd': 6, 'l': 4, 'gd': '+35', 'pts': 60},
                {'pos': 4, 'team': 'Bayer Leverkusen', 'icon': '🔴', 'p': 28, 'w': 17, 'd': 6, 'l': 5, 'gd': '+28', 'pts': 57},
                {'pos': 5, 'team': 'Union Berlin', 'icon': '🔴', 'p': 28, 'w': 15, 'd': 7, 'l': 6, 'gd': '+20', 'pts': 52},
                {'pos': 6, 'team': 'Eintracht Frankfurt', 'icon': '⚫', 'p': 28, 'w': 14, 'd': 7, 'l': 7, 'gd': '+15', 'pts': 49}
            ],
            'ligue1': [
                {'pos': 1, 'team': 'PSG', 'icon': '🔵', 'p': 28, 'w': 22, 'd': 4, 'l': 2, 'gd': '+50', 'pts': 70},
                {'pos': 2, 'team': 'Marseille', 'icon': '⚪', 'p': 28, 'w': 19, 'd': 6, 'l': 3, 'gd': '+38', 'pts': 63},
                {'pos': 3, 'team': 'Monaco', 'icon': '🔴', 'p': 28, 'w': 18, 'd': 5, 'l': 5, 'gd': '+32', 'pts': 59},
                {'pos': 4, 'team': 'Lyon', 'icon': '🔵', 'p': 28, 'w': 16, 'd': 7, 'l': 5, 'gd': '+25', 'pts': 55},
                {'pos': 5, 'team': 'Lille', 'icon': '🔴', 'p': 28, 'w': 15, 'd': 6, 'l': 7, 'gd': '+18', 'pts': 51},
                {'pos': 6, 'team': 'Nice', 'icon': '🔴', 'p': 28, 'w': 14, 'd': 7, 'l': 7, 'gd': '+12', 'pts': 49}
            ]
        }
        
        self.players = [
            {'name': 'Marcus Sterling', 'position': 'Forward', 'team': 'Manchester City', 'icon': '⚽', 'goals': 24, 'assists': 12, 'apps': 28},
            {'name': 'David Rodriguez', 'position': 'Midfielder', 'team': 'Liverpool', 'icon': '🎯', 'goals': 8, 'assists': 18, 'apps': 27},
            {'name': 'Alessandro Santos', 'position': 'Defender', 'team': 'Arsenal', 'icon': '🛡️', 'goals': 3, 'assists': 5, 'apps': 26},
            {'name': 'James Wilson', 'position': 'Goalkeeper', 'team': 'Chelsea', 'icon': '🧤', 'cleanSheets': 15, 'saves': 85, 'apps': 28}
        ]
        
        self.fixtures = [
            {'home': 'Liverpool', 'homeIcon': '🔴', 'away': 'Arsenal', 'awayIcon': '⚫', 'date': 'Saturday, Feb 1', 'time': '15:00', 'filter': 'today'},
            {'home': 'Manchester City', 'homeIcon': '🔵', 'away': 'Tottenham', 'awayIcon': '⚪', 'date': 'Saturday, Feb 1', 'time': '17:30', 'filter': 'today'},
            {'home': 'Manchester United', 'homeIcon': '🔴', 'away': 'Newcastle', 'awayIcon': '⚪', 'date': 'Sunday, Feb 2', 'time': '14:00', 'filter': 'tomorrow'},
            {'home': 'Chelsea', 'homeIcon': '🔵', 'away': 'Brighton', 'awayIcon': '🟡', 'date': 'Sunday, Feb 2', 'time': '16:30', 'filter': 'tomorrow'},
            {'home': 'Aston Villa', 'homeIcon': '🔴', 'away': 'West Ham', 'awayIcon': '⚫', 'date': 'Monday, Feb 3', 'time': '20:00', 'filter': 'week'}
        ]

data = FootballData()

# API ENDPOINTS
@app.route('/api/live-scores')
def get_live_scores():
    return jsonify(data.live_matches)

@app.route('/api/news')
def get_news():
    category = request.args.get('category', 'all')
    if category == 'all':
        return jsonify(data.news)
    return jsonify([n for n in data.news if n['category'] == category])

@app.route('/api/standings/<league>')
def get_standings(league):
    return jsonify(data.standings.get(league, []))

@app.route('/api/players')
def get_players():
    return jsonify(data.players)

@app.route('/api/fixtures')
def get_fixtures():
    filter_type = request.args.get('filter', 'all')
    if filter_type == 'all':
        return jsonify(data.fixtures)
    return jsonify([f for f in data.fixtures if f['filter'] == filter_type])

@app.route('/api/update-score/<int:match_id>')
def update_score(match_id):
    """Simulate live score updates"""
    for match in data.live_matches:
        if match['id'] == match_id and match['status'] == 'LIVE':
            if isinstance(match['time'], int) and match['time'] < 90:
                match['time'] += 1
                # Random goal
                if random.random() > 0.95:
                    if random.random() > 0.5:
                        match['homeScore'] += 1
                        return jsonify({'success': True, 'goal': 'home', 'match': match})
                    else:
                        match['awayScore'] += 1
                        return jsonify({'success': True, 'goal': 'away', 'match': match})
            return jsonify({'success': True, 'goal': None, 'match': match})
    return jsonify({'success': False})

@app.route('/api/search')
def search():
    query = request.args.get('q', '').lower()
    results = {
        'teams': [],
        'players': [],
        'news': []
    }
    
    # Search in standings
    for league_teams in data.standings.values():
        for team in league_teams:
            if query in team['team'].lower():
                results['teams'].append(team)
    
    # Search in players
    for player in data.players:
        if query in player['name'].lower() or query in player['team'].lower():
            results['players'].append(player)
    
    # Search in news
    for article in data.news:
        if query in article['title'].lower() or query in article['excerpt'].lower():
            results['news'].append(article)
    
    return jsonify(results)

# MAIN PAGE
@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# HTML TEMPLATE (Same as before but using API calls)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FootballHub - Python Powered</title>
    <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Exo+2:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #0A1628;
            --secondary: #1A2942;
            --accent: #00FF88;
            --live-red: #FF3B5C;
            --text-primary: #FFFFFF;
            --text-secondary: #94A3B8;
            --card-bg: #141E33;
            --border: #2A3F5F;
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Exo 2', sans-serif;
            background: var(--primary);
            color: var(--text-primary);
            line-height: 1.6;
            overflow-x: hidden;
        }
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: 
                radial-gradient(circle at 20% 50%, rgba(0, 255, 136, 0.1) 0%, transparent 50%),
                radial-gradient(circle at 80% 80%, rgba(255, 59, 92, 0.08) 0%, transparent 50%);
            pointer-events: none;
            z-index: 0;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 20px;
            position: relative;
            z-index: 1;
        }
        header {
            background: rgba(26, 41, 66, 0.95);
            backdrop-filter: blur(10px);
            position: sticky;
            top: 0;
            z-index: 1000;
            border-bottom: 1px solid var(--border);
        }
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 0;
            gap: 20px;
        }
        .logo {
            font-family: 'Bebas Neue', sans-serif;
            font-size: 2rem;
            font-weight: bold;
            background: linear-gradient(135deg, var(--accent) 0%, #00CCFF 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 2px;
        }
        .python-badge {
            background: linear-gradient(135deg, #3776ab 0%, #ffd43b 100%);
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 700;
            color: white;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .search-box {
            position: relative;
            flex: 1;
            max-width: 300px;
        }
        .search-input {
            width: 100%;
            padding: 10px 40px 10px 15px;
            background: var(--card-bg);
            border: 2px solid var(--border);
            border-radius: 25px;
            color: var(--text-primary);
            font-size: 0.9rem;
        }
        .search-input:focus {
            outline: none;
            border-color: var(--accent);
        }
        .search-btn {
            position: absolute;
            right: 10px;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            color: var(--accent);
            font-size: 1.2rem;
            cursor: pointer;
        }
        .section-nav {
            background: var(--card-bg);
            border-bottom: 1px solid var(--border);
            position: sticky;
            top: 81px;
            z-index: 999;
            padding: 15px 0;
        }
        .section-nav-buttons {
            display: flex;
            gap: 15px;
            overflow-x: auto;
        }
        .section-nav-btn {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 12px 24px;
            background: var(--secondary);
            border: 2px solid var(--border);
            border-radius: 30px;
            color: var(--text-secondary);
            text-decoration: none;
            font-weight: 600;
            font-size: 0.9rem;
            white-space: nowrap;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        .section-nav-btn:hover,
        .section-nav-btn.active {
            background: var(--accent);
            color: var(--primary);
            border-color: var(--accent);
        }
        .hero {
            padding: 60px 0;
        }
        .hero-content {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 30px;
        }
        .featured-match {
            background: linear-gradient(135deg, var(--secondary) 0%, var(--card-bg) 100%);
            border-radius: 20px;
            padding: 40px;
            border: 1px solid var(--border);
        }
        .live-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: var(--live-red);
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 700;
            font-size: 0.85rem;
            text-transform: uppercase;
            margin-bottom: 20px;
            animation: pulse 2s ease-in-out infinite;
        }
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        .live-dot {
            width: 8px;
            height: 8px;
            background: white;
            border-radius: 50%;
            animation: blink 1.5s ease-in-out infinite;
        }
        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
        .match-details {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin: 30px 0;
        }
        .team {
            text-align: center;
            flex: 1;
        }
        .team-logo {
            width: 80px;
            height: 80px;
            background: var(--secondary);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 15px;
            font-size: 2rem;
            border: 2px solid var(--border);
            transition: transform 0.3s ease;
        }
        .team:hover .team-logo {
            transform: scale(1.1) rotate(10deg);
        }
        .team-name {
            font-weight: 700;
            font-size: 1.2rem;
            margin-bottom: 5px;
        }
        .score {
            font-family: 'Bebas Neue', sans-serif;
            font-size: 4rem;
            color: var(--accent);
            text-shadow: 0 0 30px rgba(0, 255, 136, 0.4);
            margin: 0 40px;
            letter-spacing: 4px;
        }
        .match-info {
            display: flex;
            justify-content: space-between;
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 1px solid var(--border);
        }
        .live-scores {
            background: var(--card-bg);
            border-radius: 20px;
            padding: 30px;
            border: 1px solid var(--border);
            max-height: 600px;
            overflow-y: auto;
        }
        .section-title {
            font-family: 'Bebas Neue', sans-serif;
            font-size: 1.5rem;
            margin-bottom: 20px;
            letter-spacing: 2px;
            color: var(--accent);
        }
        .live-match {
            background: var(--secondary);
            border-radius: 12px;
            padding: 15px;
            margin-bottom: 15px;
            border-left: 3px solid var(--accent);
            transition: all 0.3s ease;
            cursor: pointer;
        }
        .live-match:hover {
            transform: translateX(5px);
            background: var(--primary);
        }
        .match-time {
            font-size: 0.75rem;
            color: var(--live-red);
            font-weight: 700;
            margin-bottom: 8px;
        }
        .match-teams {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.9rem;
        }
        .match-score-small {
            font-weight: 700;
            color: var(--accent);
            font-size: 1.1rem;
        }
        .news-section,
        .standings-section,
        .players-section,
        .fixtures-section {
            padding: 60px 0;
        }
        .filter-container {
            display: flex;
            gap: 10px;
            margin-bottom: 30px;
            flex-wrap: wrap;
        }
        .filter-btn {
            padding: 10px 20px;
            background: var(--card-bg);
            border: 2px solid var(--border);
            border-radius: 25px;
            color: var(--text-secondary);
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 0.85rem;
            text-transform: uppercase;
        }
        .filter-btn:hover,
        .filter-btn.active {
            background: var(--accent);
            color: var(--primary);
            border-color: var(--accent);
        }
        .news-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 30px;
        }
        .news-card {
            background: var(--card-bg);
            border-radius: 16px;
            overflow: hidden;
            border: 1px solid var(--border);
            transition: all 0.3s ease;
            cursor: pointer;
        }
        .news-card:hover {
            transform: translateY(-5px);
            border-color: var(--accent);
            box-shadow: 0 10px 40px rgba(0, 255, 136, 0.2);
        }
        .news-image {
            width: 100%;
            height: 200px;
            background: linear-gradient(135deg, var(--secondary) 0%, var(--primary) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 3rem;
        }
        .news-content {
            padding: 25px;
        }
        .news-category {
            display: inline-block;
            background: rgba(0, 255, 136, 0.2);
            color: var(--accent);
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            margin-bottom: 12px;
        }
        .news-title {
            font-size: 1.2rem;
            font-weight: 700;
            margin-bottom: 10px;
            line-height: 1.4;
        }
        .news-excerpt {
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-bottom: 15px;
        }
        .news-meta {
            display: flex;
            justify-content: space-between;
            color: var(--text-secondary);
            font-size: 0.8rem;
            padding-top: 15px;
            border-top: 1px solid var(--border);
        }
        .league-tabs {
            display: flex;
            gap: 15px;
            margin-bottom: 30px;
            flex-wrap: wrap;
        }
        .league-tab {
            padding: 12px 24px;
            background: var(--card-bg);
            border: 2px solid var(--border);
            border-radius: 30px;
            color: var(--text-secondary);
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            font-size: 0.85rem;
        }
        .league-tab:hover,
        .league-tab.active {
            background: var(--accent);
            color: var(--primary);
            border-color: var(--accent);
        }
        .standings-table {
            background: var(--card-bg);
            border-radius: 16px;
            overflow: hidden;
            border: 1px solid var(--border);
        }
        table {
            width: 100%;
            border-collapse: collapse;
        }
        th {
            background: var(--secondary);
            padding: 20px 15px;
            text-align: left;
            font-weight: 700;
            text-transform: uppercase;
            font-size: 0.85rem;
            color: var(--accent);
        }
        td {
            padding: 18px 15px;
            border-bottom: 1px solid var(--border);
        }
        tbody tr {
            transition: all 0.3s ease;
            cursor: pointer;
        }
        tbody tr:hover {
            background: var(--secondary);
        }
        .position {
            font-weight: 700;
            color: var(--accent);
            font-size: 1.1rem;
        }
        .team-cell {
            display: flex;
            align-items: center;
            gap: 12px;
            font-weight: 600;
        }
        .team-icon {
            width: 30px;
            height: 30px;
            background: var(--secondary);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.9rem;
        }
        .players-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
        }
        .player-card {
            background: var(--card-bg);
            border-radius: 16px;
            padding: 30px;
            border: 1px solid var(--border);
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
            position: relative;
            overflow: hidden;
        }
        .player-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, var(--accent) 0%, var(--live-red) 100%);
            transform: scaleX(0);
            transition: transform 0.3s ease;
        }
        .player-card:hover::before {
            transform: scaleX(1);
        }
        .player-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 50px rgba(0, 255, 136, 0.2);
        }
        .player-avatar {
            width: 100px;
            height: 100px;
            background: linear-gradient(135deg, var(--secondary) 0%, var(--primary) 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 20px;
            font-size: 2.5rem;
            border: 3px solid var(--accent);
        }
        .player-name {
            font-size: 1.3rem;
            font-weight: 700;
            margin-bottom: 5px;
        }
        .player-position {
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-bottom: 20px;
        }
        .player-stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 20px;
            padding-top: 20px;
            border-top: 1px solid var(--border);
        }
        .stat {
            text-align: center;
        }
        .stat-value {
            font-family: 'Bebas Neue', sans-serif;
            font-size: 1.8rem;
            color: var(--accent);
            display: block;
        }
        .stat-label {
            font-size: 0.75rem;
            color: var(--text-secondary);
            text-transform: uppercase;
        }
        .fixtures-grid {
            display: grid;
            gap: 20px;
        }
        .fixture-card {
            background: var(--card-bg);
            border-radius: 16px;
            padding: 25px;
            border: 1px solid var(--border);
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            align-items: center;
            gap: 30px;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        .fixture-card:hover {
            border-color: var(--accent);
            transform: translateX(5px);
        }
        .fixture-team {
            display: flex;
            align-items: center;
            gap: 15px;
        }
        .fixture-team.away {
            flex-direction: row-reverse;
            text-align: right;
        }
        .fixture-vs {
            font-size: 0.85rem;
            color: var(--text-secondary);
            text-align: center;
        }
        .fixture-time {
            font-family: 'Bebas Neue', sans-serif;
            font-size: 1.5rem;
            color: var(--accent);
            display: block;
            margin-top: 5px;
        }
        .fixture-date {
            font-size: 0.75rem;
            color: var(--text-secondary);
            text-transform: uppercase;
        }
        footer {
            background: var(--secondary);
            border-top: 1px solid var(--border);
            padding: 40px 0 20px;
            margin-top: 60px;
        }
        .footer-bottom {
            text-align: center;
            padding-top: 20px;
            border-top: 1px solid var(--border);
            color: var(--text-secondary);
            font-size: 0.9rem;
        }
        .notification {
            position: fixed;
            top: 100px;
            right: 20px;
            background: var(--card-bg);
            border: 2px solid var(--accent);
            border-radius: 12px;
            padding: 20px;
            max-width: 350px;
            box-shadow: 0 10px 40px rgba(0, 255, 136, 0.3);
            z-index: 10000;
            display: none;
            animation: slideIn 0.5s ease-out;
        }
        @keyframes slideIn {
            from { transform: translateX(400px); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        .notification.show {
            display: block;
        }
        .notification-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }
        .notification-title {
            font-weight: 700;
            color: var(--accent);
        }
        .notification-close {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
        }
        @media (max-width: 968px) {
            .hero-content {
                grid-template-columns: 1fr;
            }
            .news-grid,
            .players-grid {
                grid-template-columns: 1fr;
            }
            .fixture-card {
                grid-template-columns: 1fr;
                text-align: center;
            }
            .fixture-team,
            .fixture-team.away {
                flex-direction: column;
                text-align: center;
            }
        }
    </style>
</head>
<body>
    <div id="notification" class="notification">
        <div class="notification-header">
            <span class="notification-title">⚽ Notification</span>
            <button class="notification-close" onclick="closeNotification()">×</button>
        </div>
        <div id="notification-content"></div>
    </div>

    <header>
        <div class="container">
            <nav>
                <div class="logo">⚽ FOOTBALLHUB</div>
                <div class="python-badge">
                    <span>🐍</span>
                    <span>Python Powered</span>
                </div>
                <div class="search-box">
                    <input type="text" class="search-input" placeholder="Search..." id="searchInput">
                    <button class="search-btn" onclick="performSearch()">🔍</button>
                </div>
            </nav>
        </div>
    </header>

    <div class="section-nav">
        <div class="container">
            <div class="section-nav-buttons">
                <a href="#live" class="section-nav-btn active">⚡ Live Scores</a>
                <a href="#matches" class="section-nav-btn">📅 Fixtures</a>
                <a href="#news" class="section-nav-btn">📰 News</a>
                <a href="#standings" class="section-nav-btn">🏆 Standings</a>
                <a href="#players" class="section-nav-btn">⭐ Players</a>
            </div>
        </div>
    </div>

    <section class="hero" id="live">
        <div class="container">
            <div class="hero-content">
                <div class="featured-match">
                    <div class="live-badge">
                        <div class="live-dot"></div>
                        <span>LIVE NOW</span>
                    </div>
                    <div class="match-details">
                        <div class="team">
                            <div class="team-logo">🔴</div>
                            <div class="team-name" id="homeTeam">Manchester United</div>
                            <div style="color: var(--text-secondary); font-size: 0.85rem;">Home</div>
                        </div>
                        <div class="score" id="featuredScore">2 - 1</div>
                        <div class="team">
                            <div class="team-logo">🔵</div>
                            <div class="team-name" id="awayTeam">Chelsea FC</div>
                            <div style="color: var(--text-secondary); font-size: 0.85rem;">Away</div>
                        </div>
                    </div>
                    <div class="match-info">
                        <span>⚽ Premier League</span>
                        <span>📍 Old Trafford</span>
                        <span id="matchTime">🕐 67' - 2nd Half</span>
                    </div>
                </div>

                <div class="live-scores">
                    <h2 class="section-title">Live Scores</h2>
                    <div id="liveScoresContainer">Loading...</div>
                </div>
            </div>
        </div>
    </section>

    <section class="news-section" id="news">
        <div class="container">
            <h2 class="section-title">Latest News</h2>
            
            <div class="filter-container">
                <button class="filter-btn active" onclick="filterNews('all')">All News</button>
                <button class="filter-btn" onclick="filterNews('transfer')">Transfers</button>
                <button class="filter-btn" onclick="filterNews('match')">Match Reports</button>
                <button class="filter-btn" onclick="filterNews('player')">Player Focus</button>
                <button class="filter-btn" onclick="filterNews('analysis')">Analysis</button>
            </div>

            <div class="news-grid" id="newsGrid">Loading...</div>
        </div>
    </section>

    <section class="standings-section" id="standings">
        <div class="container">
            <h2 class="section-title">League Standings</h2>
            
            <div class="league-tabs">
                <button class="league-tab active" onclick="changeLeague('premier')">Premier League</button>
                <button class="league-tab" onclick="changeLeague('laliga')">La Liga</button>
                <button class="league-tab" onclick="changeLeague('seriea')">Serie A</button>
                <button class="league-tab" onclick="changeLeague('bundesliga')">Bundesliga</button>
                <button class="league-tab" onclick="changeLeague('ligue1')">Ligue 1</button>
            </div>

            <div id="standingsTable">Loading...</div>
        </div>
    </section>

    <section class="players-section" id="players">
        <div class="container">
            <h2 class="section-title">Top Players</h2>
            <div class="players-grid" id="playersGrid">Loading...</div>
        </div>
    </section>

    <section class="fixtures-section" id="matches">
        <div class="container">
            <h2 class="section-title">Upcoming Fixtures</h2>
            
            <div class="filter-container">
                <button class="filter-btn active" onclick="filterFixtures('today')">Today</button>
                <button class="filter-btn" onclick="filterFixtures('tomorrow')">Tomorrow</button>
                <button class="filter-btn" onclick="filterFixtures('week')">This Week</button>
                <button class="filter-btn" onclick="filterFixtures('all')">All Fixtures</button>
            </div>

            <div class="fixtures-grid" id="fixturesGrid">Loading...</div>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="footer-bottom">
                <p>⚽ FootballHub - Python Flask Powered | &copy; 2026 | Real-time API updates</p>
            </div>
        </div>
    </footer>

    <script>
        // API CALLS
        async function fetchLiveScores() {
            const response = await fetch('/api/live-scores');
            const matches = await response.json();
            const container = document.getElementById('liveScoresContainer');
            
            container.innerHTML = matches.map(match => {
                const timeDisplay = match.status === 'LIVE' ? `⚡ ${match.time}' - LIVE` : 
                                   match.status === 'HT' ? `⏰ HT` : `⏰ ${match.time}`;
                const scoreDisplay = match.status === 'UPCOMING' ? 'vs' : `${match.homeScore} - ${match.awayScore}`;
                
                return `
                    <div class="live-match">
                        <div class="match-time">${timeDisplay}</div>
                        <div class="match-teams">
                            <span>${match.home}</span>
                            <span class="match-score-small">${scoreDisplay}</span>
                            <span>${match.away}</span>
                        </div>
                    </div>
                `;
            }).join('');
        }

        async function filterNews(category) {
            document.querySelectorAll('.news-section .filter-btn').forEach(btn => {
                btn.classList.toggle('active', btn.textContent.toLowerCase().includes(category) || category === 'all' && btn.textContent.includes('All'));
            });
            
            const response = await fetch(`/api/news?category=${category}`);
            const news = await response.json();
            const grid = document.getElementById('newsGrid');
            
            grid.innerHTML = news.map(n => `
                <div class="news-card" onclick="showNotification('Opening: ${n.title}')">
                    <div class="news-image">${n.icon}</div>
                    <div class="news-content">
                        <span class="news-category">${n.category}</span>
                        <h3 class="news-title">${n.title}</h3>
                        <p class="news-excerpt">${n.excerpt}</p>
                        <div class="news-meta">
                            <span>${n.time}</span>
                            <span>By ${n.author}</span>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        async function changeLeague(league) {
            document.querySelectorAll('.league-tab').forEach(tab => {
                tab.classList.toggle('active', tab.textContent.toLowerCase().includes(league.replace('seriea', 'serie').replace('ligue1', 'ligue')));
            });
            
            const response = await fetch(`/api/standings/${league}`);
            const standings = await response.json();
            const container = document.getElementById('standingsTable');
            
            container.innerHTML = `
                <div class="standings-table">
                    <table>
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Team</th>
                                <th>P</th>
                                <th>W</th>
                                <th>D</th>
                                <th>L</th>
                                <th>GD</th>
                                <th>Pts</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${standings.map(team => `
                                <tr onclick="showNotification('Loading ${team.team} profile...')">
                                    <td><span class="position">${team.pos}</span></td>
                                    <td>
                                        <div class="team-cell">
                                            <div class="team-icon">${team.icon}</div>
                                            <span>${team.team}</span>
                                        </div>
                                    </td>
                                    <td>${team.p}</td>
                                    <td>${team.w}</td>
                                    <td>${team.d}</td>
                                    <td>${team.l}</td>
                                    <td>${team.gd}</td>
                                    <td><strong>${team.pts}</strong></td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        }

        async function fetchPlayers() {
            const response = await fetch('/api/players');
            const players = await response.json();
            const grid = document.getElementById('playersGrid');
            
            grid.innerHTML = players.map(player => `
                <div class="player-card" onclick="showNotification('Loading ${player.name} profile...')">
                    <div class="player-avatar">${player.icon}</div>
                    <h3 class="player-name">${player.name}</h3>
                    <p class="player-position">${player.position} • ${player.team}</p>
                    <div class="player-stats">
                        ${player.position === 'Goalkeeper' ? `
                            <div class="stat">
                                <span class="stat-value">${player.cleanSheets}</span>
                                <span class="stat-label">Clean Sheets</span>
                            </div>
                            <div class="stat">
                                <span class="stat-value">${player.saves}</span>
                                <span class="stat-label">Saves</span>
                            </div>
                        ` : `
                            <div class="stat">
                                <span class="stat-value">${player.goals}</span>
                                <span class="stat-label">Goals</span>
                            </div>
                            <div class="stat">
                                <span class="stat-value">${player.assists}</span>
                                <span class="stat-label">Assists</span>
                            </div>
                        `}
                        <div class="stat">
                            <span class="stat-value">${player.apps}</span>
                            <span class="stat-label">Apps</span>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        async function filterFixtures(filter) {
            document.querySelectorAll('.fixtures-section .filter-btn').forEach(btn => {
                btn.classList.toggle('active', btn.textContent.toLowerCase().includes(filter) || filter === 'all' && btn.textContent.includes('All'));
            });
            
            const response = await fetch(`/api/fixtures?filter=${filter}`);
            const fixtures = await response.json();
            const grid = document.getElementById('fixturesGrid');
            
            grid.innerHTML = fixtures.map(fixture => `
                <div class="fixture-card" onclick="showNotification('✅ Added ${fixture.home} vs ${fixture.away} to calendar')">
                    <div class="fixture-team">
                        <div class="team-icon">${fixture.homeIcon}</div>
                        <div>
                            <div class="team-name">${fixture.home}</div>
                            <div class="fixture-date">Home</div>
                        </div>
                    </div>
                    <div class="fixture-vs">
                        <span class="fixture-date">${fixture.date}</span>
                        <span class="fixture-time">${fixture.time}</span>
                    </div>
                    <div class="fixture-team away">
                        <div class="team-icon">${fixture.awayIcon}</div>
                        <div>
                            <div class="team-name">${fixture.away}</div>
                            <div class="fixture-date">Away</div>
                        </div>
                    </div>
                </div>
            `).join('');
        }

        async function performSearch() {
            const query = document.getElementById('searchInput').value;
            if (!query.trim()) return;
            
            const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
            const results = await response.json();
            
            const totalResults = results.teams.length + results.players.length + results.news.length;
            showNotification(`🔍 Found ${totalResults} results for "${query}"`);
        }

        function showNotification(message) {
            const notification = document.getElementById('notification');
            const content = document.getElementById('notification-content');
            content.textContent = message;
            notification.classList.add('show');
            
            setTimeout(() => {
                notification.classList.remove('show');
            }, 4000);
        }

        function closeNotification() {
            document.getElementById('notification').classList.remove('show');
        }

        // SMOOTH SCROLLING
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });

        // SEARCH ON ENTER
        document.getElementById('searchInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                performSearch();
            }
        });

        // INITIALIZE
        async function init() {
            await fetchLiveScores();
            await filterNews('all');
            await changeLeague('premier');
            await fetchPlayers();
            await filterFixtures('today');
            
            // Auto-update live scores every 30 seconds
            setInterval(fetchLiveScores, 30000);
            
            showNotification('🐍 Python Flask server is running! All data is live from the backend.');
        }

        window.addEventListener('load', init);

        console.log('%c⚽ FootballHub - Python Flask Powered!', 'font-size: 20px; font-weight: bold; color: #00FF88;');
        console.log('%c🐍 Backend API is running on Flask', 'font-size: 14px; color: #3776ab;');
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    import os
    
    # Get port from environment variable (for deployment platforms)
    port = int(os.environ.get('PORT', 5000))
    
    # Disable debug mode in production
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    print("=" * 60)
    print("⚽ FOOTBALLHUB - PYTHON FLASK SERVER")
    print("=" * 60)
    print("\n🐍 Server is starting...")
    print(f"🌍 Environment: {'Development' if debug else 'Production'}")
    print(f"📡 Port: {port}")
    print("\n📡 API Endpoints available:")
    print("   - /api/live-scores")
    print("   - /api/news?category=all")
    print("   - /api/standings/<league>")
    print("   - /api/players")
    print("   - /api/fixtures?filter=today")
    print("   - /api/search?q=query")
    
    if debug:
        print("\n✅ Open your browser and navigate to:")
        print(f"   http://localhost:{port}")
    
    print("\n" + "=" * 60 + "\n")
    
    # Run the app
    app.run(
        debug=debug,
        host='0.0.0.0',  # Important: allows external connections
        port=port
    )
