import csv

# Mapping of hero names to their tiers based on mlbb.io
tier_mapping = {
    # SS Tier
    'Yi Sun-shin': 'SS',
    'Wanwan': 'SS',
    'Lancelot': 'SS',
    'Floryn': 'SS',
    'Hayabusa': 'SS',
    'Natan': 'SS',
    
    # S Tier
    'Aamon': 'S',
    'Gloo': 'S',
    'Grock': 'S',
    'Arlott': 'S',
    'Fredrinn': 'S',
    'Kalea': 'S',
    'Estes': 'S',
    'Diggie': 'S',
    'Angela': 'S',
    'Cici': 'S',
    'Irithel': 'S',
    'Badang': 'S',
    'Alucard': 'S',
    
    # A Tier
    'Rafaela': 'A',
    'Saber': 'A',
    'Zetian': 'A',
    'Franco': 'A',
    'Fanny': 'A',
    'Sun': 'A',
    'Uranus': 'A',
    'Lapu-Lapu': 'A',
    'Lesley': 'A',
    'Minsitthar': 'A',
    'Hanzo': 'A',
    "Chang'e": 'A',
    'Yu Zhong': 'A',
    'Belerick': 'A',
    'Kadita': 'A',
    'Kimmy': 'A',
    'Phoveus': 'A',
    'Julian': 'A',
    'Alice': 'A',
    'Granger': 'A',
    'X.Borg': 'A',
    'Freya': 'A',
    'Baxia': 'A',
    'Argus': 'A',
    'Pharsa': 'A',
    'Gusion': 'A',
    
    # B Tier
    'Zhuxin': 'B',
    'Selena': 'B',
    'Hanabi': 'B',
    'Lolita': 'B',
    'Tigreal': 'B',
    'Gatotkaca': 'B',
    'Ixia': 'B',
    'Mathilda': 'B',
    'Eudora': 'B',
    'Melissa': 'B',
    'Ruby': 'B',
    'Carmilla': 'B',
    'Roger': 'B',
    'Moskov': 'B',
    'Helcurt': 'B',
    'Khufra': 'B',
    'Chou': 'B',
    'Yin': 'B',
    'Joy': 'B',
    'Lukas': 'B',
    'Chip': 'B',
    'Yve': 'B',
    'Layla': 'B',
    'Masha': 'B',
    'Kagura': 'B',
    'Guinevere': 'B',
    'Xavier': 'B',
    'Karina': 'B',
    'Popol and Kupa': 'B',
    'Vexana': 'B',
    'Minotaur': 'B',
    'Brody': 'B',
    'Johnson': 'B',
    
    # C Tier
    'Miya': 'C',
    'Gord': 'C',
    'Natalia': 'C',
    'Beatrix': 'C',
    'Clint': 'C',
    'Akai': 'C',
    'Terizla': 'C',
    'Ling': 'C',
    'Esmeralda': 'C',
    'Cyclops': 'C',
    'Cecilion': 'C',
    'Odette': 'C',
    'Bruno': 'C',
    'Nana': 'C',
    'Aulus': 'C',
    'Atlas': 'C',
    'Benedetta': 'C',
    'Khaleed': 'C',
    'Hylos': 'C',
    'Kaja': 'C',
    'Valir': 'C',
    'Bane': 'C',
    'Alpha': 'C',
    'Lunox': 'C',
    'Harley': 'C',
    'Zilong': 'C',
    'Faramis': 'C',
    'Novaria': 'C',
    'Edith': 'C',
    'Zhask': 'C',
    'Nolan': 'C',
    'Hilda': 'C',
    
    # D Tier
    'Silvanna': 'D',
    'Dyrroth': 'D',
    'Leomord': 'D',
    'Thamuz': 'D',
    'Vale': 'D',
    'Suyou': 'D',
    'Karrie': 'D',
    'Aldous': 'D',
    'Lylia': 'D',
    'Luo Yi': 'D',
    'Jawhead': 'D',
    'Barats': 'D',
    'Aurora': 'D',
    'Claude': 'D',
    'Harith': 'D',
    'Paquito': 'D',
    'Valentina': 'D',
    'Martis': 'D',
    'Balmond': 'D'
}

def add_tier_column():
    # Read the existing CSV
    with open('mlbb_hero_stats.csv', 'r') as infile:
        reader = csv.reader(infile)
        header = next(reader)  # Get the header
        rows = list(reader)  # Get all data rows
    
    # Add Tier to header
    header.append('Tier')
    
    # Process each row
    updated_rows = []
    for row in rows:
        if len(row) > 1:  # Make sure row has data
            hero_name = row[1]  # Hero name is in the second column
            tier = tier_mapping.get(hero_name, 'N/A')  # Get tier or 'N/A' if not found
            row.append(tier)
            updated_rows.append(row)
    
    # Write the updated data back to CSV
    with open('mlbb_hero_stats.csv', 'w', newline='') as outfile:
        writer = csv.writer(outfile)
        writer.writerow(header)
        writer.writerows(updated_rows)
    
    print("Tier column has been added to mlbb_hero_stats.csv")

if __name__ == "__main__":
    add_tier_column()
