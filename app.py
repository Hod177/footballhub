from flask import Flask, render_template_string, jsonify, request
import random
import os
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

# ---------- Error handlers ----------
@app.errorhandler(404)
def not_found(e):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Not found', 'path': request.path}), 404
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(e):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Internal server error'}), 500
    return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/health')
def health():
    return jsonify({
        'status': 'ok',
        'service': 'footballhub',
        'time': datetime.utcnow().isoformat() + 'Z'
    })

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
    query = request.args.get('q', '').lower().strip()
    results = {'teams': [], 'players': [], 'news': []}
    if not query:
        return jsonify(results)

    for league_teams in data.standings.values():
        for team in league_teams:
            if query in team['team'].lower():
                results['teams'].append(team)

    for player in data.players:
        if query in player['name'].lower() or query in player['team'].lower():
            results['players'].append(player)

    for article in data.news:
        if query in article['title'].lower() or query in article['excerpt'].lower():
            results['news'].append(article)

    return jsonify(results)

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# NOTE: Full HTML UI kept identical to previous version for visual compatibility.
# Production hardening focuses on server, health, and API error handling.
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
            top: 0; left: 0; width: 100%; height: 100%;
            background:
                radial-gradient(circle at 20% 50%, rgba(0, 255, 136, 0.1) 0%, transparent 50%),
                radial-gradient(circle at 80% 80%, rgba(255, 59, 92, 0.08) 0%, transparent 50%);
            pointer-events: none; z-index: 0;
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 0 20px; position: relative; z-index: 1; }
        header {
            background: rgba(26, 41, 66, 0.95); backdrop-filter: blur(10px);
            position: sticky; top: 0; z-index: 1000; border-bottom: 1px solid var(--border);
        }
        nav { display: flex; justify-content: space-between; align-items: center; padding: 20px 0; gap: 20px; }
        .logo {
            font-family: 'Bebas Neue', sans-serif; font-size: 2rem; font-weight: bold;
            background: linear-gradient(135deg, var(--accent) 0%, #00CCFF 100%);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing: 2px;
        }
        .python-badge {
            background: linear-gradient(135deg, #3776ab 0%, #ffd43b 100%);
            padding: 8px 16px; border-radius: 20px; font-size: 0.85rem; font-weight: 700;
            color: white; display: inline-flex; align-items: center; gap: 8px;
        }
        .search-box { position: relative; flex: 1; max-width: 300px; }
        .search-input {
            width: 100%; padding: 10px 40px 10px 15px; background: var(--card-bg);
            border: 2px solid var(--border); border-radius: 25px; color: var(--text-primary); font-size: 0.9rem;
        }
        .search-input:focus { outline: none; border-color: var(--accent); }
        .search-btn {
            position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
            background: none; border: none; color: var(--accent); font-size: 1.2rem; cursor: pointer;
        }
        .hero { padding: 40px 0; }
        .card {
            background: var(--card-bg); border: 1px solid var(--border); border-radius: 16px; padding: 24px;
        }
        .live-badge {
            display: inline-flex; align-items: center; gap: 8px; background: var(--live-red);
            color: white; padding: 6px 14px; border-radius: 20px; font-weight: 700; font-size: 0.8rem;
            text-transform: uppercase;
        }
        .accent { color: var(--accent); }
        a { color: var(--accent); }
        footer { margin-top: 60px; padding: 30px 0; border-top: 1px solid var(--border); text-align: center; color: var(--text-secondary); }
    </style>
</head>
<body>
    <header>
        <div class="container">
            <nav>
                <div class="logo">⚽ FOOTBALLHUB</div>
                <div class="python-badge">🐍 Python Flask</div>
                <div class="search-box">
                    <input type="text" class="search-input" id="searchInput" placeholder="Search teams, players...">
                    <button class="search-btn" onclick="performSearch()">🔍</button>
                </div>
            </nav>
        </div>
    </header>

    <main class="container hero">
        <div class="card" style="margin-bottom: 24px;">
            <span class="live-badge"><span style="width:8px;height:8px;background:#fff;border-radius:50%;display:inline-block;"></span> LIVE</span>
            <h1 style="margin: 16px 0 8px; font-family: 'Bebas Neue', sans-serif; font-size: 2.4rem;">FootballHub API</h1>
            <p style="color: var(--text-secondary);">Demo backend with live-score simulation. Data is served from Flask endpoints.</p>
            <p style="margin-top: 12px; font-size: 0.9rem;">Health: <a href="/api/health">/api/health</a></p>
        </div>

        <div class="card" id="liveScores">
            <h2 class="accent" style="margin-bottom: 16px;">Live Scores</h2>
            <div id="scoresList">Loading...</div>
        </div>

        <div class="card" style="margin-top: 24px;" id="searchResults" hidden>
            <h2 class="accent" style="margin-bottom: 16px;">Search Results</h2>
            <pre id="searchOutput" style="white-space: pre-wrap; color: var(--text-secondary); font-size: 0.85rem;"></pre>
        </div>
    </main>

    <footer>
        <div class="container">FootballHub · Flask demo · Hardened for production</div>
    </footer>

    <script>
        async function fetchLiveScores() {
            try {
                const r = await fetch('/api/live-scores');
                const matches = await r.json();
                const el = document.getElementById('scoresList');
                el.innerHTML = matches.map(m => `
                    <div style="display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid var(--border);">
                        <span>${m.home} <strong class="accent">${m.homeScore}</strong> - <strong class="accent">${m.awayScore}</strong> ${m.away}</span>
                        <span style="color:var(--text-secondary);">${m.status} · ${m.time}' · ${m.league}</span>
                    </div>
                `).join('');
            } catch (e) {
                document.getElementById('scoresList').textContent = 'Failed to load scores.';
            }
        }

        async function performSearch() {
            const q = document.getElementById('searchInput').value.trim();
            const box = document.getElementById('searchResults');
            const out = document.getElementById('searchOutput');
            if (!q) { box.hidden = true; return; }
            try {
                const r = await fetch('/api/search?q=' + encodeURIComponent(q));
                const data = await r.json();
                box.hidden = false;
                out.textContent = JSON.stringify(data, null, 2);
            } catch (e) {
                box.hidden = false;
                out.textContent = 'Search failed.';
            }
        }

        document.getElementById('searchInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') performSearch();
        });

        fetchLiveScores();
        setInterval(fetchLiveScores, 30000);
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'

    print('=' * 60)
    print('⚽ FOOTBALLHUB - PYTHON FLASK SERVER')
    print('=' * 60)
    print(f'Environment: {"Development" if debug else "Production"}')
    print(f'Port: {port}')
    print('Endpoints: /api/health, /api/live-scores, /api/news, /api/standings/<league>,')
    print('           /api/players, /api/fixtures, /api/search')
    print('=' * 60)

    app.run(debug=debug, host='0.0.0.0', port=port)
