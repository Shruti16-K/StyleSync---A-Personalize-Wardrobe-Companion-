from django.db import models

class profile(models.Model):
    name= models.CharField(max_length=50)
    userId= models.CharField(max_length=15)
    password= models.CharField(max_length=10)

class MakeupShade(models.Model):
    skin_tone = models.CharField(max_length=100)
    undertone = models.CharField(max_length=100)
    base_shade = models.CharField(max_length=100)
    BaseHexcode = models.CharField(max_length=7)
    concealer_shade = models.CharField(max_length=100)
    ConcealerHexcode = models.CharField(max_length=7)
    lipstick_shade = models.CharField(max_length=100)
    LipstickHexcode = models.CharField(max_length=7)

    # class Meta:
    #     db_table='MakeupShade'

    def __str__(self):
        return f"{self.skin_tone} - {self.undertone} - {self.base_shade}"


# class MakeupShade(models.Model):
#     SKINTONE_CHOICES= [
#         ('fair', 'Fair'),
#         ('medium', 'Medium'),
#         ('tan/olive', 'Tan/Olive'),
#         ('dark', 'Dark'),
#     ]
#     UNDERTONE_CHOICES= [
#         ('cool', 'Cool'),
#         ('warm', 'Warm'),
#         ('neutral', 'Neutral'),
#     ]
#     # shade_type = models.CharField(max_length=20)  # e.g., 'base', 'concealer', 'lipstick'
#     # shade_name = models.CharField(max_length=50)
#     # hex_code = models.CharField(max_length=7)  # e.g., '#FFFFFF'
#     skintone = models.CharField(max_length=20, choices=SKINTONE_CHOICES)
#     undertone = models.CharField(max_length=20, choices=UNDERTONE_CHOICES)
#     BaseShade = models.CharField(max_length=100)
#     BaseHexcode = models.CharField(max_length=7)
#     Concealer = models.CharField(max_length=100)
#     ConcealerHexcode = models.CharField(max_length=7)

#     def __str__(self):
#         return f"{self.shade_name} ({self.shade_type})"
    


