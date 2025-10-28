import os
import django
import pandas as pd

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StyleSync.settings')
django.setup()

from models import MakeupShade

# Read the Excel file
df = pd.read_excel('F:\6th sem\MiniProject 2\Database - copy')  # Update with your Excel file path

# Iterate through the DataFrame and save each record to the database
for index, row in df.iterrows():
    MakeupShade.objects.create(
        skin_tone=row['Skin Tone'],
        undertone=row['Undertone'],
        base_shade=row['Base Shade'],
        BaseHexcode=row['Base Hexcode'],
        concealer_shade=row['Concealer Shade'],
        ConcealerHexcode=row['Concealer Hexcode'],
        lipstick_shade=row['Lipstick Shade'],
        LipstickHexcode=row['Lipstick Hexcode']
    )

print("Data imported successfully!")
