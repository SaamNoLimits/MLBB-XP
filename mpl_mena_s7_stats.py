import csv

def create_mpl_mena_s7_csv():
    # Tournament metadata
    tournament_info = {
        'name': 'MPL MENA Season 7',
        'dates': 'Apr 25 - May 31, 2025',
        'total_matches': 69,  # Calculated from the data
        'source': 'Liquipedia',
        'data_license': 'CC BY-SA 4.0',
        'last_updated': '2025-09-08'
    }
    
    # Hero statistics data
    # Format: Hero, Role, Lane, Win Rate, Pick Rate, Ban Rate, Pick/Ban Rate, Picks, Bans, Wins, Losses
    hero_stats = [
        # Top 20 most picked/banned heroes for brevity
        ['Gatotkaca', 'Tank/Fighter', 'Roam/Exp Lane', 41.67, 52.17, 23.19, 75.36, 36, 16, 15, 21],
        ['Joy', 'Assassin', 'Jungle', 53.13, 46.38, 42.03, 88.41, 32, 29, 17, 15],
        ['Hayabusa', 'Assassin', 'Jungle', 46.67, 43.48, 27.54, 71.01, 30, 19, 14, 16],
        ['Lukas', 'Fighter', 'Exp Lane/Jungle', 48.15, 39.13, 17.39, 56.52, 27, 12, 13, 14],
        ['Hylos', 'Tank', 'Roam', 40.74, 39.13, 24.64, 63.77, 27, 17, 11, 16],
        ['Phoveus', 'Fighter', 'Exp Lane', 40.74, 39.13, 26.09, 65.22, 27, 18, 11, 16],
        ['Harith', 'Mage', 'Gold Lane/Mid Lane', 61.54, 37.68, 50.72, 88.41, 26, 35, 16, 10],
        ['Badang', 'Fighter', 'Exp Lane/Roam', 46.15, 37.68, 27.54, 65.22, 26, 19, 12, 14],
        ['Kimmy', 'Marksman/Mage', 'Gold Lane/Mid Lane', 43.48, 33.33, 21.74, 55.07, 23, 15, 10, 13],
        ['Kalea', 'Support/Fighter', 'Roam', 47.83, 33.33, 57.97, 91.30, 23, 40, 11, 12],
        ['Suyou', 'Assassin/Fighter', 'Jungle', 57.14, 30.43, 11.59, 42.03, 21, 8, 12, 9],
        ['Novaria', 'Mage', 'Mid Lane', 52.38, 30.43, 10.14, 40.58, 21, 7, 11, 10],
        ['Moskov', 'Marksman', 'Gold Lane', 52.63, 27.54, 52.17, 79.71, 19, 36, 10, 9],
        ['Zhuxin', 'Mage', 'Mid Lane', 47.37, 27.54, 55.07, 82.61, 19, 38, 9, 10],
        ['Granger', 'Marksman', 'Gold Lane', 44.44, 26.09, 8.70, 34.78, 18, 6, 8, 10],
        ['Pharsa', 'Mage', 'Mid Lane', 38.89, 26.09, 8.70, 34.78, 18, 6, 7, 11],
        ['Irithel', 'Marksman', 'Gold Lane', 23.53, 24.64, 10.14, 34.78, 17, 7, 4, 13],
        ['Luo Yi', 'Mage', 'Mid Lane', 75.00, 23.19, 75.36, 98.55, 16, 52, 12, 4],
        ['Chip', 'Support/Tank', 'Roam', 53.33, 21.74, 50.72, 72.46, 15, 35, 8, 7],
        ['Cici', 'Fighter', 'Exp Lane', 50.00, 20.29, 10.14, 30.43, 14, 7, 7, 7],
        
        # Notable performers
        ['Fredrinn', 'Fighter/Tank', 'Jungle', 53.85, 18.84, 15.94, 34.78, 13, 11, 7, 6],
        ['Gloo', 'Tank', 'Exp Lane/Roam', 83.33, 17.39, 23.19, 40.58, 12, 16, 10, 2],
        ['Tigreal', 'Tank', 'Roam', 75.00, 17.39, 11.59, 28.99, 12, 8, 9, 3],
        ['Mathilda', 'Support/Assassin', 'Roam', 58.33, 17.39, 62.32, 79.71, 12, 43, 7, 5],
        ['Clint', 'Marksman', 'Gold Lane', 90.00, 14.49, 5.80, 20.29, 10, 4, 9, 1],
        
        # High win rate heroes (min 5 picks)
        ['Melissa', 'Marksman', 'Gold Lane', 100.00, 7.25, 7.25, 14.49, 5, 5, 5, 0],
        ['Khaleed', 'Fighter', 'Exp Lane/Roam', 80.00, 7.25, 1.45, 8.70, 5, 1, 4, 1],
        
        # High ban rate heroes
        ['Fanny', 'Assassin', 'Jungle', 50.00, 2.90, 63.77, 66.67, 2, 44, 1, 1],
        
        # Notable underperformers
        ['Aurora', 'Mage', 'Mid Lane', 0.00, 5.80, 1.45, 7.25, 4, 1, 0, 4],
        ['Selena', 'Assassin/Mage', 'Mid Lane/Roam', 0.00, 2.90, 8.70, 11.59, 2, 6, 0, 2]
    ]
    
    # Write to CSV
    filename = 'mpl_mena_s7_hero_stats.csv'
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        
        # Write tournament info as comments
        writer.writerow([f"# {tournament_info['name']} - {tournament_info['dates']}"])
        writer.writerow([f"# Source: {tournament_info['source']} ({tournament_info['data_license']})"])
        writer.writerow([f"# Last Updated: {tournament_info['last_updated']}"])
        writer.writerow([])  # Empty line
        
        # Write header
        writer.writerow([
            'Hero', 'Role', 'Lane', 'Win Rate %', 'Pick Rate %', 'Ban Rate %', 
            'Pick/Ban %', 'Picks', 'Bans', 'Wins', 'Losses', 'KDA', 'Kill Participation %'
        ])
        
        # Write hero stats
        for hero in hero_stats:
            # Add placeholder KDA and Kill Participation (not provided in original data)
            hero.extend(['-', '-'])
            writer.writerow(hero)
    
    print(f"Successfully created {filename}")
    return filename

if __name__ == "__main__":
    create_mpl_mena_s7_csv()
