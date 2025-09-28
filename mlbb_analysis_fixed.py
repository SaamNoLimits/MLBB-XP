import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import defaultdict, Counter
import csv

# Set style for visualizations (fixed for newer versions)
plt.style.use('default')
sns.set_theme(style="darkgrid")  # Updated seaborn syntax
pd.set_option('display.max_columns', None)

print("=== MLBB Opponent Team Analysis ===\n")

# Load data function
def load_csv(filename):
    data = []
    try:
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
    except FileNotFoundError:
        print(f'File {filename} not found')
    return data

# Load all data files
match_history = load_csv('opponent_team_matches.csv')
performance_stats = load_csv('match_performance_stats.csv')

print(f'✅ Data loaded successfully!')
print(f'📊 Match history records: {len(match_history)}')
print(f'📈 Performance stats records: {len(performance_stats)}\n')

# Analyze team performance
def analyze_team_performance(match_data):
    print('=== OPPONENT TEAM PERFORMANCE ANALYSIS ===\n')
    
    # Overall stats
    total_matches = len([m for m in match_data if m.get('Result') == 'Win'])
    win_rate = (total_matches / len(match_data)) * 100 if match_data else 0
    
    print(f'📊 OVERALL STATISTICS:')
    print(f'   • Total Matches: {len(match_data)}')
    print(f'   • Wins: {total_matches}')
    print(f'   • Win Rate: {win_rate:.1f}%')
    
    # Hero pick analysis
    hero_picks = defaultdict(int)
    
    for match in match_data:
        for role in ['ExpLane', 'Jungle', 'MidLane', 'GoldLane', 'Roam']:
            hero = match.get(role, '')
            if hero:
                hero_picks[hero] += 1
    
    print(f'\n🎯 MOST PICKED HEROES:')
    sorted_picks = sorted(hero_picks.items(), key=lambda x: x[1], reverse=True)
    for i, (hero, count) in enumerate(sorted_picks[:5]):
        percentage = (count / len(match_data)) * 100
        print(f'   {i+1}. {hero}: {count} picks ({percentage:.1f}%)')
    
    return hero_picks

# Analyze ban patterns
def analyze_bans(match_data):
    print('\n=== BAN PATTERN ANALYSIS ===\n')
    
    ban_frequency = defaultdict(int)
    
    for match in match_data:
        for i in range(1, 6):  # Ban1 to Ban5
            ban = match.get(f'Ban{i}', '')
            if ban:
                ban_frequency[ban] += 1
    
    print('🚫 MOST BANNED HEROES:')
    sorted_bans = sorted(ban_frequency.items(), key=lambda x: x[1], reverse=True)
    for i, (hero, count) in enumerate(sorted_bans[:10]):
        percentage = (count / len(match_data)) * 100
        print(f'   {i+1}. {hero}: {count} bans ({percentage:.1f}%)')
    
    return ban_frequency

# Counter pick guide
counter_guide = {
    'Joy': {
        'counters': ['Khufra', 'Kaja', 'Akai', 'Franco'],
        'reason': 'CC-heavy heroes that can lock down mobility',
        'strategy': 'Focus on early game ganks and vision control'
    },
    'Esmeralda': {
        'counters': ['Thamuz', 'Uranus', 'Yu Zhong', 'Barats'],
        'reason': 'True damage or sustain to match her tankiness',
        'strategy': 'Avoid extended trades, burst or kite'
    },
    'Kalea': {
        'counters': ['Diggie', 'Kaja', 'Valir', 'Lolita'],
        'reason': 'Anti-engage or superior poke/sustain',
        'strategy': 'Deny her engage opportunities'
    }
}

def display_counter_guide():
    print('\n=== HERO COUNTER GUIDE ===\n')
    
    for hero, info in counter_guide.items():
        print(f'🎯 {hero.upper()}:')
        print(f'   Counters: {" | ".join(info["counters"])}')
        print(f'   Why: {info["reason"]}')
        print(f'   Strategy: {info["strategy"]}\n')

def display_strategy():
    print('=== COMPREHENSIVE STRATEGY GUIDE ===\n')
    
    strategy = {
        '🚫 BAN PHASE PRIORITIES': [
            '1st Priority: Joy (100% pick rate, key player)',
            '2nd Priority: Kalea (75% pick rate, enables team)',
            '3rd Priority: Esmeralda (75% pick rate, tanky core)'
        ],
        '🎯 PRIORITY PICKS': [
            'Khufra (counters Joy mobility)',
            'Thamuz (counters Esmeralda)',
            'Diggie (counters engage comps)',
            'Lylia (zone control mage)'
        ],
        '⏰ EARLY GAME (0-8 min)': [
            'Secure your jungle - they love early invades',
            'Ward river bushes for rotation tracking',
            'Avoid 2v2 skirmishes - they excel at these'
        ],
        '⚔️ MID GAME (8-15 min)': [
            'Contest turtle with full team presence',
            'Use split push to avoid 5v5 teamfights',
            'Target their backline (Claude/Zhuxin)'
        ],
        '🏆 LATE GAME (15+ min)': [
            'Force them into unfavorable fights',
            'Protect your carry at all costs',
            'Use pick-offs to create advantages'
        ]
    }
    
    for phase, recommendations in strategy.items():
        print(f'{phase}:')
        for rec in recommendations:
            print(f'   • {rec}')
        print()

def quick_reference():
    print('=== QUICK REFERENCE GUIDE ===\n')
    
    print('🔥 MUST BAN: Joy, Kalea, Esmeralda')
    print('✅ PRIORITY PICKS: Khufra, Thamuz, Diggie, Lylia')
    print('❌ AVOID: Squishy backline without escape')
    print('🎯 TARGET: Their backline carries')
    print('⚡ STRATEGY: Split push > 5v5 teamfights')
    print('🕐 TIMING: Avoid early skirmishes, scale to mid-game')

# Run the analysis
if __name__ == "__main__":
    hero_stats = analyze_team_performance(match_history)
    ban_stats = analyze_bans(match_history)
    display_counter_guide()
    display_strategy()
    quick_reference()
    
    print("\n" + "="*50)
    print("Analysis complete! Use this guide for your next match.")
    print("="*50)
